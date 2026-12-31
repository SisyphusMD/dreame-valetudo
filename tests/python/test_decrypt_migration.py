"""The recon disaster-recovery decrypt: a self-heal invariant (no layout-version bump) that turns
each robot's sealed ``get_staged`` dumps into restorable, gzip-compressed ``.dd.gz`` images —
idempotent, never-clobber, non-fatal, opt-out-able, and ordered AFTER the structural move so it sees
the final on-disk location."""

from __future__ import annotations

import gzip
import hashlib
import json
import os
import random
import stat
import types
import warnings
import zipfile
from pathlib import Path

import pytest
from conftest import ScriptedConsole

from dreame_valetudo import dust_decrypt
from dreame_valetudo import migrate as M
from dreame_valetudo.constants import RECOVERY_DUMP_NAMES
from dreame_valetudo.dust_decrypt import PERIOD, xor_stream
from dreame_valetudo.recovery import (
    PROVENANCE_FILE,
    RECOVERY_REFRESH_FILE,
    begin_recovery_refresh,
    note_recovery_publishing,
    read_recovery_provenance,
    write_recovery_provenance,
)
from dreame_valetudo.workspace import RECOVERY_BACKUP_ZIP


def _keystream() -> bytes:
    return bytes((i * 37 + 11) & 0xFF for i in range(PERIOD))


@pytest.fixture(autouse=True)
def trust_test_keystream(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        dust_decrypt, "DUST_KEYSTREAM_SHA256", hashlib.sha256(_keystream()).hexdigest()
    )


def _fake_flash(nblocks: int = 4) -> bytes:
    """A plausible flash image: mostly 0x00 fill with a header and sparse scattered data."""
    img = bytearray(PERIOD * nblocks)
    img[512:520] = b"EFI PART"
    img[8192:8196] = b"TOC0"
    for i in range(0, len(img), 4099):
        img[i] = (i // 4099) & 0xFF
    return bytes(img)


def _dense_flash(seed: int, nblocks: int = 16) -> bytes:
    """A dense slice (rootfs/userdata of an in-use robot): real data, not 0x00-dominated. Enough
    blocks that the majority vote can't spuriously zero it on its own."""
    return random.Random(seed).randbytes(PERIOD * nblocks)


def _seed_sealed(recon: Path, *names: str) -> bytes:
    """Write sealed (XOR-obfuscated) dumps for the given names; return the shared plaintext."""
    recon.mkdir(parents=True, exist_ok=True)
    plain = _fake_flash()
    sealed = xor_stream(plain, _keystream())
    for name in names or ("dustx100",):
        (recon / f"{name}.bin").write_bytes(sealed)
    return plain


def _seed_mixed(recon: Path) -> dict[str, bytes]:
    """Seal a realistic recovery backup: a sparse boot slice plus two dense slices, each with its own
    plaintext. Return name -> plaintext."""
    recon.mkdir(parents=True, exist_ok=True)
    plains = {"dustx100": _fake_flash(16), "dustx101": _dense_flash(1), "dustx102": _dense_flash(2)}
    for name, plain in plains.items():
        (recon / f"{name}.bin").write_bytes(xor_stream(plain, _keystream()))
    return plains


def test_decrypt_produces_restorable_ddgz(tmp_path: Path) -> None:
    recon = tmp_path / "recon"
    plain = _seed_sealed(recon, "dustx100", "dustx101", "dustx102")
    n = M.decrypt_recovery_backup(recon, {}, ScriptedConsole())
    assert n == 3
    for name in ("dustx100", "dustx101", "dustx102"):
        out = recon / f"{name}.dd.gz"
        assert out.is_file()
        assert gzip.decompress(out.read_bytes()) == plain  # restorable to the exact stock image
        assert (recon / f"{name}.bin").is_file()  # sealed original left untouched
        assert stat.S_IMODE(out.stat().st_mode) == 0o600


def test_decrypt_dense_slices_via_shared_keystream(tmp_path: Path) -> None:
    """An in-use robot's rootfs/userdata slices are dense (not 0x00-dominated) and cannot decrypt on
    their own; the sparse boot slice pooled alongside them anchors the shared keystream so all three
    are recovered to their own plaintext."""
    recon = tmp_path / "recon"
    plains = _seed_mixed(recon)
    assert M.decrypt_recovery_backup(recon, {}, ScriptedConsole()) == 3
    for name, plain in plains.items():
        assert gzip.decompress((recon / f"{name}.dd.gz").read_bytes()) == plain


def test_decrypt_streams_sealed_images_in_bounded_chunks(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    recon = tmp_path / "recon"
    plains = _seed_mixed(recon)
    chunk_sizes: list[int] = []
    original = dust_decrypt.xor_stream

    def record_chunk(data: bytes, keystream: bytes) -> bytes:
        chunk_sizes.append(len(data))
        return original(data, keystream)

    monkeypatch.setattr(dust_decrypt, "xor_stream", record_chunk)
    assert M.decrypt_recovery_backup(recon, {}, ScriptedConsole()) == 3
    assert chunk_sizes and max(chunk_sizes) <= PERIOD * 8
    for name, plain in plains.items():
        assert gzip.decompress((recon / f"{name}.dd.gz").read_bytes()) == plain


def test_decrypt_reheals_dense_slices_after_partial_run(tmp_path: Path) -> None:
    """Re-run recovery when only the dense slices are pending (a prior run decrypted the sparse boot
    slice). Its .bin is still on disk and must be pooled back into the vote — otherwise the dense
    slices can't be recovered. Regression: 0.2.0 voted per-slice and left an in-use robot's dense
    slices undecryptable."""
    recon = tmp_path / "recon"
    plains = _seed_mixed(recon)
    (recon / "dustx100.dd.gz").write_bytes(gzip.compress(plains["dustx100"]))  # already decrypted
    assert M.decrypt_recovery_backup(recon, {}, ScriptedConsole()) == 2  # only the two dense pending
    for name in ("dustx101", "dustx102"):
        assert gzip.decompress((recon / f"{name}.dd.gz").read_bytes()) == plains[name]


def test_decrypt_gaps_only_and_never_clobbers(tmp_path: Path) -> None:
    recon = tmp_path / "recon"
    _seed_sealed(recon, "dustx100")
    (recon / "dustx100.dd.gz").write_bytes(b"SENTINEL")  # pretend it was already decrypted
    assert M.decrypt_recovery_backup(recon, {}, ScriptedConsole()) == 0
    assert (recon / "dustx100.dd.gz").read_bytes() == b"SENTINEL"  # not re-created, not clobbered


def test_decrypt_refresh_atomically_replaces_a_stale_restorable_image(tmp_path: Path) -> None:
    recon = tmp_path / "recon"
    old_plain = _seed_sealed(recon, "dustx100")
    assert M.decrypt_recovery_backup(recon, {}, ScriptedConsole()) == 1
    out = recon / "dustx100.dd.gz"
    assert gzip.decompress(out.read_bytes()) == old_plain

    new_plain = bytearray(old_plain)
    new_plain[4096:4104] = b"REFRESH!"
    (recon / "dustx100.bin").write_bytes(xor_stream(bytes(new_plain), _keystream()))

    assert M.decrypt_recovery_backup(recon, {}, ScriptedConsole(), refresh=True) == 1
    assert gzip.decompress(out.read_bytes()) == bytes(new_plain)


def test_failed_decrypt_refresh_preserves_the_prior_restorable_image(tmp_path: Path) -> None:
    recon = tmp_path / "recon"
    _seed_sealed(recon, "dustx100")
    assert M.decrypt_recovery_backup(recon, {}, ScriptedConsole()) == 1
    out = recon / "dustx100.dd.gz"
    before = out.read_bytes()
    (recon / "dustx100.bin").write_bytes(random.Random(9).randbytes(PERIOD * 16))

    assert M.decrypt_recovery_backup(recon, {}, ScriptedConsole(), refresh=True) == 0
    assert out.read_bytes() == before
    assert (recon / ".decrypt-refresh").is_file()

    new_plain = _fake_flash()
    new_plain = new_plain[:4096] + b"RETRY-OK" + new_plain[4104:]
    (recon / "dustx100.bin").write_bytes(xor_stream(new_plain, _keystream()))
    assert M.decrypt_recovery_backup(recon, {}, ScriptedConsole()) == 1
    assert gzip.decompress(out.read_bytes()) == new_plain
    assert not (recon / ".decrypt-refresh").exists()


def test_interrupted_refresh_publication_retries_the_whole_generation(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    recon = tmp_path / "recon"
    old_plains = _seed_mixed(recon)
    assert M.decrypt_recovery_backup(recon, {}, ScriptedConsole()) == 3
    new_plains: dict[str, bytes] = {}
    for index, (name, plain) in enumerate(old_plains.items(), 1):
        refreshed = bytearray(plain)
        refreshed[4096:4104] = f"NEW-{index:04d}".encode()
        new_plains[name] = bytes(refreshed)
        (recon / f"{name}.bin").write_bytes(xor_stream(bytes(refreshed), _keystream()))

    original_replace = Path.replace

    def interrupt_second_publish(source: Path, target: Path) -> Path:
        if source.name == "dustx101.dd.gz.refresh.tmp":
            raise KeyboardInterrupt
        return original_replace(source, target)

    with monkeypatch.context() as patcher:
        patcher.setattr(Path, "replace", interrupt_second_publish)
        with pytest.raises(KeyboardInterrupt):
            M.decrypt_recovery_backup(recon, {}, ScriptedConsole(), refresh=True)

    assert (recon / ".decrypt-refresh").is_file()
    assert gzip.decompress((recon / "dustx100.dd.gz").read_bytes()) == new_plains["dustx100"]
    assert gzip.decompress((recon / "dustx101.dd.gz").read_bytes()) == old_plains["dustx101"]

    assert M.decrypt_recovery_backup(recon, {}, ScriptedConsole()) == 3
    assert not (recon / ".decrypt-refresh").exists()
    for name, plain in new_plains.items():
        assert gzip.decompress((recon / f"{name}.dd.gz").read_bytes()) == plain


def test_decrypt_is_idempotent(tmp_path: Path) -> None:
    recon = tmp_path / "recon"
    _seed_sealed(recon, "dustx100")
    assert M.decrypt_recovery_backup(recon, {}, ScriptedConsole()) == 1
    assert M.decrypt_recovery_backup(recon, {}, ScriptedConsole()) == 0  # second run is a no-op


def test_decrypt_opt_out(tmp_path: Path) -> None:
    recon = tmp_path / "recon"
    _seed_sealed(recon, "dustx100")
    recon.chmod(0o755)
    (recon / "dustx100.bin").chmod(0o644)
    assert M.decrypt_recovery_backup(recon, {"DREAME_NO_DECRYPT": "1"}, ScriptedConsole()) == 0
    assert not (recon / "dustx100.dd.gz").exists()
    assert stat.S_IMODE(recon.stat().st_mode) == 0o700
    assert stat.S_IMODE((recon / "dustx100.bin").stat().st_mode) == 0o600


def test_decrypt_skips_non_obfuscated_data(tmp_path: Path) -> None:
    recon = tmp_path / "recon"
    recon.mkdir(parents=True)
    # High-entropy, no dominant fill (enough blocks that the majority-vote key can't spuriously zero
    # it): not this obfuscation scheme, so keystream recovery raises, which is caught and skipped (never fatal).
    (recon / "dustx100.bin").write_bytes(random.Random(1234).randbytes(PERIOD * 16))
    assert M.decrypt_recovery_backup(recon, {}, ScriptedConsole()) == 0
    assert not (recon / "dustx100.dd.gz").exists()


def test_decrypt_writes_nothing_for_constant_xor_offset_key(tmp_path: Path) -> None:
    recon = tmp_path / "recon"
    recon.mkdir(parents=True)
    key = _keystream()
    plains = {
        "dustx100": bytes(PERIOD * 4),
        "dustx101": bytes([0xFF]) * (PERIOD * 20),
    }
    for name, plain in plains.items():
        (recon / f"{name}.bin").write_bytes(xor_stream(plain, key))

    assert M.decrypt_recovery_backup(recon, {}, ScriptedConsole()) == 0
    assert not list(recon.glob("*.dd.gz"))


def test_decrypt_skips_when_low_disk(tmp_path: Path, monkeypatch) -> None:
    recon = tmp_path / "recon"
    _seed_sealed(recon, "dustx100")
    monkeypatch.setattr(M.shutil, "disk_usage", lambda _p: types.SimpleNamespace(free=1))
    assert M.decrypt_recovery_backup(recon, {}, ScriptedConsole()) == 0
    assert not (recon / "dustx100.dd.gz").exists()


def test_decrypt_reserves_for_every_pending_output(tmp_path: Path, monkeypatch) -> None:
    recon = tmp_path / "recon"
    _seed_sealed(recon, "dustx100", "dustx101", "dustx102")
    one_dump = (recon / "dustx100.bin").stat().st_size
    monkeypatch.setattr(
        M.shutil, "disk_usage", lambda _p: types.SimpleNamespace(free=one_dump * 2)
    )
    assert M.decrypt_recovery_backup(recon, {}, ScriptedConsole()) == 0
    assert not list(recon.glob("*.dd.gz"))


def test_decrypt_memory_failure_is_nonfatal_and_names_the_opt_out(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    recon = tmp_path / "recon"
    _seed_sealed(recon, "dustx100")
    monkeypatch.setattr(
        dust_decrypt, "recover_shared_keystream_files",
        lambda _paths: (_ for _ in ()).throw(MemoryError("allocation failed")),
    )
    console = ScriptedConsole()
    assert M.decrypt_recovery_backup(recon, {}, console) == 0
    assert "DREAME_NO_DECRYPT=1" in console.text()


def test_decrypt_missing_recon_dir_is_noop(tmp_path: Path) -> None:
    assert M.decrypt_recovery_backup(tmp_path / "nope", {}, ScriptedConsole()) == 0


def test_rename_legacy_recovery_backup_forward(tmp_path: Path) -> None:
    recon = tmp_path / "recon"
    recon.mkdir(parents=True)
    (recon / "dreame_samples.zip").write_bytes(b"zip")
    M._rename_legacy_recovery_backup(recon, ScriptedConsole())
    assert not (recon / "dreame_samples.zip").exists()
    assert (recon / "dreame_recovery_backup.zip").read_bytes() == b"zip"


def test_rename_never_clobbers_existing(tmp_path: Path) -> None:
    recon = tmp_path / "recon"
    recon.mkdir(parents=True)
    (recon / "dreame_samples.zip").write_bytes(b"old")
    (recon / "dreame_recovery_backup.zip").write_bytes(b"new")  # already migrated forward
    M._rename_legacy_recovery_backup(recon, ScriptedConsole())
    assert (recon / "dreame_recovery_backup.zip").read_bytes() == b"new"  # kept, not clobbered
    assert (recon / "dreame_samples.zip").read_bytes() == b"old"  # legacy left as-is


def test_migrate_heals_recon_backups_after_structural_move(tmp_path: Path) -> None:
    """Ordering guarantee: a legacy (v0) workspace with a sealed dump AND a pre-rename zip in the OLD
    location gets everything MOVED to the consolidated layout, then renamed + decrypted there — the
    upkeep runs after the move."""
    old_recon = tmp_path / "dreame-valetudo-work" / "robots" / "kitchen" / "recon"
    plain = _seed_sealed(old_recon, "dustx100")
    (old_recon / "dreame_samples.zip").write_bytes(b"zip")
    M.migrate({"HOME": str(tmp_path)}, ScriptedConsole())
    new_recon = tmp_path / "dreame-valetudo" / "work" / "robots" / "kitchen" / "recon"
    assert (new_recon / "dustx100.bin").is_file()  # moved into the v1 layout
    assert gzip.decompress((new_recon / "dustx100.dd.gz").read_bytes()) == plain  # decrypted there
    assert (new_recon / "dreame_recovery_backup.zip").read_bytes() == b"zip"  # renamed forward there
    assert not (new_recon / "dreame_samples.zip").exists()
    assert not (tmp_path / "dreame-valetudo-work").exists()  # old path removed, not symlinked forward


def test_decrypt_permission_repair_failure_is_nonfatal(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    recon = tmp_path / "recon"
    _seed_sealed(recon, "dustx100")
    monkeypatch.setattr(
        M, "protect_private_dir", lambda _path: (_ for _ in ()).throw(PermissionError("read-only")),
    )
    console = ScriptedConsole()

    assert M.decrypt_recovery_backup(recon, {}, console) == 0
    assert "could not restrict recovery-backup permissions" in console.text()
    assert not (recon / "dustx100.dd.gz").exists()


def test_refresh_refuses_to_start_without_a_durable_pending_marker(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    recon = tmp_path / "recon"
    _seed_sealed(recon, "dustx100")
    marker = recon / ".decrypt-refresh"
    real_write = Path.write_text

    def fail_marker(path: Path, *args: object, **kwargs: object) -> int:
        if path == marker:
            raise PermissionError("read-only")
        return real_write(path, *args, **kwargs)

    monkeypatch.setattr(Path, "write_text", fail_marker)
    console = ScriptedConsole()

    assert M.decrypt_recovery_backup(recon, {}, console, refresh=True) == 0
    assert "could not record the recovery refresh" in console.text()
    assert not list(recon.glob("*.dd.gz"))


def test_unknown_free_space_does_not_refuse_decryption_on_a_guess(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    recon = tmp_path / "recon"
    plain = _seed_sealed(recon, "dustx100")
    monkeypatch.setattr(
        M.shutil, "disk_usage", lambda _path: (_ for _ in ()).throw(OSError("unmounted")),
    )

    assert M.decrypt_recovery_backup(recon, {}, ScriptedConsole()) == 1
    assert gzip.decompress((recon / "dustx100.dd.gz").read_bytes()) == plain


def test_one_failed_nonrefresh_output_does_not_block_other_recovery_slices(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    recon = tmp_path / "recon"
    _seed_sealed(recon, "dustx100", "dustx101")
    original = dust_decrypt.xor_file
    calls = 0

    def fail_first(source, write, keystream):
        nonlocal calls
        calls += 1
        if calls == 1:
            raise OSError("disk full")
        return original(source, write, keystream)

    monkeypatch.setattr(dust_decrypt, "xor_file", fail_first)
    console = ScriptedConsole()

    assert M.decrypt_recovery_backup(recon, {}, console) == 1
    assert not (recon / "dustx100.dd.gz").exists()
    assert (recon / "dustx101.dd.gz").is_file()
    assert "could not decrypt dustx100.bin" in console.text()


def test_failed_refresh_staging_preserves_every_prior_decrypted_slice(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    recon = tmp_path / "recon"
    _seed_sealed(recon, "dustx100", "dustx101")
    assert M.decrypt_recovery_backup(recon, {}, ScriptedConsole()) == 2
    before = {path.name: path.read_bytes() for path in recon.glob("*.dd.gz")}
    monkeypatch.setattr(
        dust_decrypt, "xor_file", lambda *_args: (_ for _ in ()).throw(OSError("disk full")),
    )

    assert M.decrypt_recovery_backup(recon, {}, ScriptedConsole(), refresh=True) == 0
    assert {path.name: path.read_bytes() for path in recon.glob("*.dd.gz")} == before
    assert not list(recon.glob("*.refresh.tmp"))
    assert (recon / ".decrypt-refresh").is_file()


def test_refresh_publication_error_keeps_retry_marker_and_cleans_unpublished_temps(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    recon = tmp_path / "recon"
    _seed_sealed(recon, "dustx100", "dustx101")
    original_replace = Path.replace

    def fail_publish(source: Path, target: Path) -> Path:
        if source.name.endswith(".refresh.tmp"):
            raise OSError("read-only destination")
        return original_replace(source, target)

    monkeypatch.setattr(Path, "replace", fail_publish)
    console = ScriptedConsole()

    assert M.decrypt_recovery_backup(recon, {}, console, refresh=True) == 0
    assert "refresh publication is incomplete" in console.text()
    assert (recon / ".decrypt-refresh").is_file()
    assert not list(recon.glob("*.refresh.tmp"))


def _captured(env: dict[str, str], *, binding: str = "captured-same-session") -> Path:
    """A finished capture with provenance, and a marker left by a refresh that replaced nothing."""
    recon = next(iter(M.robot_dirs(env))) / "recon"
    _seed_mixed(recon)
    write_recovery_provenance(
        recon, config="c", model_key="k", binding=binding, firmware_state="unverified",
        expected_bytes=(recon / "dustx100.bin").stat().st_size, include_decrypted=False,
    )
    begin_recovery_refresh(recon)
    _zip_dumps(recon)
    M.Robot(recon.parent).state_set("recon", "config=c model=k backup=obtained")
    return recon


def _zip_dumps(recon: Path) -> None:
    with zipfile.ZipFile(recon / RECOVERY_BACKUP_ZIP, "w", zipfile.ZIP_DEFLATED) as archive:
        for name in RECOVERY_DUMP_NAMES:
            archive.write(recon / f"{name}.bin", f"{name}.bin")


@pytest.fixture
def robot_env(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> dict[str, str]:
    robot = tmp_path / "robot"
    (robot / "recon").mkdir(parents=True)
    monkeypatch.setattr(M, "robot_dirs", lambda env: [robot])
    return {}


@pytest.mark.parametrize("binding", ["captured-same-session", "legacy-user-confirmed"])
def test_a_refresh_marker_on_an_unchanged_capture_is_dropped(
    robot_env: dict[str, str], binding: str,
) -> None:
    recon = _captured(robot_env, binding=binding)
    console = ScriptedConsole()
    M._heal_recon_backups(robot_env, console)
    assert not (recon / RECOVERY_REFRESH_FILE).exists()
    assert "no longer blocks it" in console.text()
    # Once is enough: the next launch has nothing to say.
    again = ScriptedConsole()
    M._heal_recon_backups(robot_env, again)
    assert "no longer blocks it" not in again.text()


@pytest.mark.parametrize("name", ["dustx100", "dustx101", "dustx102"])
def test_a_refresh_marker_on_a_mixed_capture_stays(robot_env: dict[str, str], name: str) -> None:
    recon = _captured(robot_env)
    path = recon / f"{name}.bin"
    data = bytearray(path.read_bytes())
    data[-1] ^= 1  # same size, so only the hash can tell
    path.write_bytes(data)
    M._heal_recon_backups(robot_env, ScriptedConsole())
    assert (recon / RECOVERY_REFRESH_FILE).exists()


@pytest.mark.parametrize("damage", [
    "no provenance", "unreadable provenance", "no sealed record", "two sealed records",
    "malformed record", "missing dump", "short dump", "deeply nested provenance", "binary provenance",
    "zip of another capture", "zip with a member too few", "broken zip", "publishing had begun",
    "publishing had begun before a new pull", "recon recorded no backup", "unreadable recon state",
    "recon state cleared", "zip with a member twice", "zip with a member too many", "damaged lzma zip",
    "marker is a pipe", "zip is a pipe",
])
def test_a_refresh_marker_stays_when_the_capture_cannot_be_proven(
    robot_env: dict[str, str], damage: str,
) -> None:
    recon = _captured(robot_env)
    provenance = recon / PROVENANCE_FILE
    data = json.loads(provenance.read_text())
    if damage == "no provenance":
        provenance.unlink()
    elif damage == "unreadable provenance":
        provenance.write_text("{")
    elif damage == "missing dump":
        (recon / "dustx102.bin").unlink()
    elif damage == "deeply nested provenance":
        provenance.write_text("[" * 200_000)
    elif damage == "binary provenance":
        provenance.write_bytes(b"\xff\xfe")
    elif damage == "zip of another capture":
        original = (recon / "dustx101.bin").read_bytes()
        (recon / "dustx101.bin").write_bytes(original[::-1])
        _zip_dumps(recon)
        (recon / "dustx101.bin").write_bytes(original)
    elif damage == "zip with a member too few":
        with zipfile.ZipFile(recon / RECOVERY_BACKUP_ZIP, "w") as archive:
            archive.write(recon / "dustx100.bin", "dustx100.bin")
    elif damage == "broken zip":
        (recon / RECOVERY_BACKUP_ZIP).write_bytes(b"PK")
    elif damage == "publishing had begun":
        note_recovery_publishing(recon)
    elif damage == "publishing had begun before a new pull":
        note_recovery_publishing(recon)
        begin_recovery_refresh(recon)
    elif damage == "recon recorded no backup":
        M.Robot(recon.parent).state_set("recon", "config=c model=k backup=missing")
    elif damage == "recon state cleared":
        M.Robot(recon.parent).state_clear("recon")
    elif damage in ("zip with a member twice", "zip with a member too many"):
        first = "dustx100.bin" if damage == "zip with a member twice" else "extra.bin"
        with zipfile.ZipFile(recon / RECOVERY_BACKUP_ZIP, "w") as archive:
            archive.writestr(first, b"another capture")
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", UserWarning)
                for dump in RECOVERY_DUMP_NAMES:
                    archive.write(recon / f"{dump}.bin", f"{dump}.bin")
    elif damage == "damaged lzma zip":
        path = recon / RECOVERY_BACKUP_ZIP
        with zipfile.ZipFile(path, "w", zipfile.ZIP_LZMA) as archive:
            for dump in RECOVERY_DUMP_NAMES:
                archive.write(recon / f"{dump}.bin", f"{dump}.bin")
        data_bytes = bytearray(path.read_bytes())
        data_bytes[60:120] = b"\xff" * 60
        path.write_bytes(data_bytes)
    elif damage in ("marker is a pipe", "zip is a pipe"):
        path = recon / (RECOVERY_REFRESH_FILE if damage == "marker is a pipe" else RECOVERY_BACKUP_ZIP)
        path.unlink()
        os.mkfifo(path)
    elif damage == "unreadable recon state":
        M.Robot(recon.parent).state_set("recon")
        (recon.parent / "state/recon").write_bytes(b"\xff\xfe")
    elif damage == "short dump":
        (recon / "dustx102.bin").write_bytes(b"x")
    else:
        if damage == "no sealed record":
            data["sources"] = {"decrypted": data["sources"]["sealed"]}
        elif damage == "two sealed records":
            del data["sources"]["sealed"]["dustx102.bin"]
        else:
            data["sources"]["sealed"]["dustx100.bin"] = "x"
        provenance.write_text(json.dumps(data))
    M._heal_recon_backups(robot_env, ScriptedConsole())
    assert (recon / RECOVERY_REFRESH_FILE).exists()


def test_a_deeply_nested_provenance_record_is_reported_as_unreadable(tmp_path: Path) -> None:
    (tmp_path / PROVENANCE_FILE).write_text("[" * 200_000)
    with pytest.raises(ValueError, match="unreadable"):
        read_recovery_provenance(tmp_path)


def test_a_marker_that_cannot_be_removed_does_not_stop_the_launch(
    robot_env: dict[str, str], monkeypatch: pytest.MonkeyPatch,
) -> None:
    recon = _captured(robot_env)

    def refuse(_path: Path) -> None:
        raise OSError("read-only")

    monkeypatch.setattr("dreame_valetudo.recovery.remove_private_file", refuse)
    M._heal_recon_backups(robot_env, ScriptedConsole())
    assert (recon / RECOVERY_REFRESH_FILE).exists()
