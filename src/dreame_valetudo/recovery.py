"""Durable provenance for the pre-root recovery capture."""

from __future__ import annotations

import gzip
import hashlib
import json
import zipfile
import zlib
from io import BufferedIOBase
from pathlib import Path
from typing import IO, Any

from .constants import RECOVERY_DUMP_NAMES
from .workspace import RECOVERY_BACKUP_ZIP, Robot, remove_private_file, write_private_text

PROVENANCE_FILE = "recovery-provenance.json"
RECOVERY_REFRESH_FILE = ".recovery-capture-refresh"
_BINDINGS = frozenset({"captured-same-session", "legacy-user-confirmed"})
STOCK_ATTESTED = "stock-user-attested"
_FIRMWARE_STATES = frozenset({STOCK_ATTESTED, "unverified"})


# The first is also what every release before #360 wrote, whatever stage it had reached.
_REFRESH_STARTED = "A replacement capture started but has not published matching provenance.\n"
_REFRESH_PUBLISHING = "A replacement capture began replacing files but has not published matching provenance.\n"


def begin_recovery_refresh(recon_dir: Path) -> None:
    marker = recon_dir / RECOVERY_REFRESH_FILE
    # A marker already there may say that publishing began; a new pull does not undo that.
    if not marker.exists():
        write_private_text(marker, _REFRESH_STARTED)


def note_recovery_publishing(recon_dir: Path) -> None:
    write_private_text(recon_dir / RECOVERY_REFRESH_FILE, _REFRESH_PUBLISHING)


def finish_recovery_refresh(recon_dir: Path) -> None:
    remove_private_file(recon_dir / RECOVERY_REFRESH_FILE)


def _stream_digest(source: IO[bytes] | BufferedIOBase) -> tuple[int, str]:
    digest = hashlib.sha256()
    total = 0
    while data := source.read(1 << 20):
        digest.update(data)
        total += len(data)
    return total, digest.hexdigest()


def _digest(path: Path, *, gzip_expanded: bool) -> tuple[int, str]:
    opener = gzip.open if gzip_expanded else Path.open
    try:
        with opener(path, "rb") as source:
            return _stream_digest(source)
    except (EOFError, OSError, zlib.error) as exc:
        raise ValueError(f"could not hash {path.name}: {exc}") from exc


def recovery_source_records(
    recon_dir: Path,
    expected_bytes: int,
    *,
    include_decrypted: bool = True,
) -> dict[str, Any]:
    """Hash each complete source generation; partial generations remain untrusted."""
    records: dict[str, Any] = {}
    groups = {
        "sealed": ([recon_dir / f"{name}.bin" for name in RECOVERY_DUMP_NAMES], False),
    }
    if include_decrypted:
        groups["decrypted"] = (
            [recon_dir / f"{name}.dd.gz" for name in RECOVERY_DUMP_NAMES], True,
        )
    for group, (paths, expanded) in groups.items():
        if not all(path.is_file() for path in paths):
            continue
        group_records: dict[str, dict[str, object]] = {}
        for path in paths:
            size, digest = _digest(path, gzip_expanded=expanded)
            if size != expected_bytes:
                break
            group_records[path.name] = {"bytes": size, "sha256": digest}
        else:
            records[group] = group_records
    return records


def write_recovery_provenance(
    recon_dir: Path,
    *,
    config: str,
    model_key: str,
    binding: str,
    firmware_state: str,
    expected_bytes: int,
    include_decrypted: bool = True,
) -> dict[str, Any]:
    if binding not in _BINDINGS:
        raise ValueError(f"unsupported recovery binding {binding!r}")
    if firmware_state not in _FIRMWARE_STATES:
        raise ValueError(f"unsupported recovery firmware state {firmware_state!r}")
    sources = recovery_source_records(
        recon_dir, expected_bytes, include_decrypted=include_decrypted,
    )
    if not sources:
        raise ValueError("no complete recovery source generation is available")
    data: dict[str, Any] = {
        "provenance_version": 1,
        "binding": binding,
        "model_key": model_key,
        "config": config,
        "firmware_state": firmware_state,
        "sources": sources,
    }
    write_private_text(
        recon_dir / PROVENANCE_FILE,
        json.dumps(data, indent=2, sort_keys=True) + "\n",
    )
    return data


def read_recovery_provenance(recon_dir: Path) -> dict[str, Any] | None:
    path = recon_dir / PROVENANCE_FILE
    if not path.exists():
        return None
    if not path.is_file():
        raise ValueError("the recovery provenance record is not a regular file")
    try:
        data = json.loads(path.read_text())
    except (OSError, RecursionError, ValueError) as exc:
        raise ValueError(f"the recovery provenance record is unreadable: {exc}") from exc
    if (not isinstance(data, dict)
            or data.get("provenance_version") != 1
            or data.get("binding") not in _BINDINGS
            or data.get("firmware_state") not in _FIRMWARE_STATES
            or not isinstance(data.get("model_key"), str)
            or not isinstance(data.get("config"), str)
            or not isinstance(data.get("sources"), dict)):
        raise ValueError("the recovery provenance record has an unsupported format")
    return data


def _zip_holds(path: Path, recorded: dict[str, dict[str, object]]) -> bool:
    with zipfile.ZipFile(path) as archive:
        members = archive.infolist()
        # Exactly what recon writes: a name can occur twice, and another decoder has its own errors.
        if (sorted(member.filename for member in members) != sorted(recorded)
                or any(member.compress_type not in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED)
                       for member in members)):
            return False
        for name, record in recorded.items():
            with archive.open(name) as source:
                if _stream_digest(source) != (record["bytes"], record["sha256"]):
                    return False
    return True


def clear_stale_recovery_refresh(robot: Robot) -> bool:
    """Drop a refresh marker whose replacement never replaced anything; True when it was dropped.

    Releases before #357 left the marker behind on a Ctrl-C during the pull. Once a robot has
    firmware-write history, recon keeps its old capture, so no pull is left to clear the marker.
    Three things keep it: a replacement that got as far as publishing, which may have a newer answer
    about stock firmware than the provenance; a recon that did not record its backup as obtained, how
    older releases leave the same case; and any dump or zip member without its recorded hash. Whatever
    cannot be read keeps it too, and never stops the launch.
    """
    recon_dir = robot.recon_dir
    marker = recon_dir / RECOVERY_REFRESH_FILE
    try:
        if not marker.is_file() or marker.read_text() != _REFRESH_STARTED:
            return False
        if "backup=obtained" not in (robot.state_get("recon") or "").split():
            return False
        provenance = read_recovery_provenance(recon_dir)
        if provenance is None:
            return False
        recorded = provenance["sources"]["sealed"]
        expected_bytes = recorded[f"{RECOVERY_DUMP_NAMES[0]}.bin"]["bytes"]
        current = recovery_source_records(recon_dir, expected_bytes, include_decrypted=False)
        if current.get("sealed") != recorded:
            return False
        archive = recon_dir / RECOVERY_BACKUP_ZIP
        if archive.exists() and not (archive.is_file() and _zip_holds(archive, recorded)):
            return False
        finish_recovery_refresh(recon_dir)
    except (KeyError, OSError, RuntimeError, TypeError, ValueError, zipfile.BadZipFile, zlib.error):
        return False
    return True
