# Hardware bench qualification

This is the release-candidate qualification plan for a real Dreame robot. It complements the
off-hardware Python and integration suites; it does not replace them. The automated suites prove
the commands and safety gates the tool *would* issue. The bench proves that the real USB, boot ROM,
bootloader, Wi-Fi, SSH, storage, power timing, and packaged binaries behave the same way.

The built-in bench runner calls the same production phase implementations as a normal run, preserves
their interactive prompts, records non-secret evidence, and checks the resulting state. Physical
transitions still require an operator: software cannot press the PCB button, move a cable, join the
robot AP, or confirm that the robot actually booted or docked.

Host qualification is separate and automatic. Linux package CI covers Debian 12/13, Ubuntu
22.04/26.04, Fedora 43/44, RHEL-compatible Rocky Linux 8/10, and openSUSE Leap 16. The
native macOS matrix covers macOS 15 and 26 on Apple Silicon. The bench campaign then
proves the USB and robot behavior that those host-only jobs cannot reach.

## Running a campaign

Use a separate campaign for each exact executable, install channel, and physical robot. A campaign
is bound to the running version, SHA-256 fingerprints of its installed package and resolved hardware
helpers, one model, and one anonymous robot identity. Robot workspaces and campaigns remain portable:
each result records the OS, release, and architecture that produced it, so moving the campaign can
build a truthful multi-host matrix instead of relabeling earlier evidence. `DREAME_BENCH_BUILD` is
an expected version check, not a label:
the runner stops if it differs from the version actually executing. Set the metadata once in the
terminal where qualification will run:

```bash
export DREAME_BENCH_CAMPAIGN=0.3.0-rc.54-x40-brew
export DREAME_BENCH_BUILD=0.3.0-rc.54
export DREAME_BENCH_CHANNEL=homebrew-rc
export DREAME_MODEL=x40-ultra
export DREAME_ROBOT=x40

dreame-valetudo bench list
dreame-valetudo bench plan
dreame-valetudo bench campaign --allow-destructive
```

`bench campaign` is the whole session in one command. It re-reads what this robot can currently
qualify before every scenario — running what is eligible and explaining every skip with the same
reason `bench plan` would give — and reports how far through it is as it goes. Eligibility is read
between scenarios rather than planned up front, because the scenarios move the robot's lifecycle as
they run. Of the eligible ones it prefers whichever needs the surface you are already on, so cable
work, AP work, and host-only work arrive in groups instead of a scenario at a time. A scenario that
stops does not end the session.

Each scenario announces where you have to be — cable, the robot's own AP, your ordinary home
network, or nowhere at all — and, when that differs from the last one, the step between the two.
The AP and home surfaces are then POLLED (for the Valetudo header, so the router answering that
address cannot satisfy it), so their arrival is detected rather than announced. It pauses for Enter
only where a person must still act and nothing is watching for it.

**It answers what it can already work out, and asks you only what you alone can settle.** Whether
the robot was already rooted comes from its own markers; which SSH key a rekey scenario should
authorize is a key generated for that scenario under the robot's workspace, novel by construction
rather than chosen from a list; the deliberately wrong serial is derived from the recorded one.
Every such answer is printed with the reason it was given and recorded in `report.json` under
`answered_automatically`, because an answer that arrives silently is indistinguishable from a person
having given it. Deliberately never answered: the stock-firmware attestation, the brick-risk accept,
the confirmations immediately before a write, the checks that the robot on this AP is the right one,
and the H3 arming phrase.

Without `--allow-destructive` it skips everything that writes firmware. Those scenarios still stop
to have their arming phrase typed out, which nothing can answer on your behalf — including the ones
that refuse before they open the USB device, because the refusal is the thing under test and a gate
cannot be assumed sound in order to skip the confirmation that exists for it failing. The
terminal-loss scenarios are named at the end instead of run: closing the terminal is the test, so a
conductor hosting them would be taken down with the run it is judging. Individual scenarios are
still available as `bench run <scenario>`.

`DREAME_SSHKEY` still wins if you set it, and `DREAME_NO_BROWSER=1` (which a campaign sets for
itself) makes the phases print a URL instead of opening it, so nothing takes the foreground away
from the terminal you are reading instructions in.

`bench plan` is the state-aware conductor view. It reads the selected robot's saved lifecycle and
the campaign report, then labels each scenario PASS, READY, WAIT, RECORD, or SPECIAL and
prints the exact command for every scenario that is safe to start now. This lets the same campaign
tool work with a fresh stock robot, a newly rooted robot, or an older already-rooted reference
without pretending that tests requiring an earlier lifecycle state were performed. It does not
touch the robot and WAIT never counts as a pass.

The core sequence is automated by `bench run`: it invokes the real phase, checks durable markers,
recovery provenance, manifested backup counts, leftover partial generations, and the absence of
superseded dangerous state. Where the result exists outside the computer, it asks for the necessary
physical observation before recording a pass. If that final question is interrupted, the campaign
records it as pending; rerunning the same scenario resumes only the observation and never repeats
the completed hardware phase. Resume is accepted only while the recorded result, current scenario
definition, selected robot, and post-phase workspace evidence still match. H3 runs add a separate
harness gate and still retain every normal production confirmation:

```bash
dreame-valetudo bench run first-root --allow-destructive
```

For safe-failure scenarios, `bench run` starts the real phase and the operator performs the action
in the table at the indicated time. The runner treats the expected stop as a pass only when
protected state, recovery artifacts, and published backups remain unchanged, and it asks the
operator to confirm that the named physical action actually occurred. The Ctrl+C recon case also
prompts for and validates a successful retry before it passes:

```bash
dreame-valetudo bench run usb-drop-recon
```

Only the scenarios shown as `record` by `bench list` remain manual. They require a research tool or
a different installed version that the running process cannot honestly impersonate. Follow the
table, then record the result explicitly, for example:

```bash
dreame-valetudo bench record upgrade-resume pass --model x40-ultra --robot x40 \
  --note "stable process finished; fresh RC launch migrated and resumed"
```

A skipped scenario is never silently treated as a pass. Its waiver must carry the reason, remaining
risk, and acceptor:

```bash
dreame-valetudo bench waive usb-drop-recon --model x40-ultra --robot x40 \
  --reason "no replaceable USB cable available" \
  --risk "physical read interruption remains unverified" --accepted-by owner
```

`dreame-valetudo bench report` exits nonzero until every scenario passed or has an explicit waiver,
and until the model, physical robot, and install channel are recorded. Every report and private
record is validated against its schema on load, and a waiver is rejected unless its private
acceptance record still matches, so a malformed or incomplete edit is refused outright. Share only
the displayed `report.json`. Robot names, config identities, credentials, state contents, and backup
paths are never written there; the physical robot appears only as an anonymized slot derived from
the campaign-local `.robot-key`, which (like `.private.json`) is private campaign bookkeeping and
must not be shared. Free-form operator notes and waiver details live only in `.private.json`; the
shareable report records only that each required field was supplied.

## Safety classes

| Class | Meaning | Examples |
|---|---|---|
| H0 | Host only; no robot contact | package launch, help/version, dependency discovery |
| H1 | Read-only robot work | FEL discovery, RAM boot to fastboot, identity and recovery reads |
| H2 | Rooted-robot maintenance | SSH identity check, factory backup, Valetudo/UI diagnosis |
| H3 | Destructive flash | first root, deliberate reflash, stock restore, terminal-loss survival during flash |

H3 scenarios require `--allow-destructive` and a typed confirmation naming both the scenario and
the anonymous campaign robot slot. That protects against accidentally pasting an RC qualification
command while a daily-use robot is attached without copying its private display name into the run
log. It is an additional harness gate; the production CLI's own model, image, identity, recovery,
and final-risk gates still run normally.

Never deliberately test these on hardware:

- unplugging USB, removing power, killing tmux, or rebooting the host while a partition write is in
  progress;
- flashing an image for another robot or model;
- changing any staged payload/image or any published restore-kit artifact and attempting to execute
  or flash it, including `payload.bin`, `check.txt`, toc1, boot/rootfs, private, and misc;
- forcing a wrong R2338/R2338H or R2394/R2253 selection;
- bypassing a non-`OKAY` fastboot result.

Those cases are mutation- and transcript-tested off-hardware. A physical run would add brick risk
without proving anything the safe rejection path cannot prove before the first write.

## Bench inventory

Record this once per qualification campaign:

- robot marketing name, underside model/revision, and whether it started stock or rooted;
- host model, OS version, CPU architecture, install channel, and CLI version;
- breakout-board revision, USB cable, direct port versus hub, and power state;
- whether the robot was ever enrolled in Dreame Home/Mi Home;
- starting workspace backup, plus an off-host copy of every recovery/factory backup;
- RC tag and SHA-256 of the installed package.

Do not put the robot config, serial, miio key, SSH private key, or factory backup contents in a
shareable report. The runner records only model keys, scenario names, exit status, elapsed time,
and the presence of expected state/backup evidence.

### Research reference baseline

Before using a physical reference robot for any experiment that could change toc0, a hardware boot
partition, or another area outside the supported rooting flow, preserve the fullest readable
baseline first. This is deliberately larger than the normal user's stock-restore kit:

- the complete `/dev/mmcblk0` user area, not only recon's three-slice boot-critical prefix;
- both `/dev/mmcblk0boot0` and `/dev/mmcblk0boot1` hardware boot areas;
- the reserved head and every named partition as separate cross-checkable images;
- GPT, partition, boot-version, config-prefix, toc0/toc1 hash, and readable eFuse observations;
- byte counts and SHA-256 hashes in a manifest, with at least two off-host copies.

Some device state is not an ordinary restorable file. eFuses are one-time hardware state, RPMB may
be authenticated or unreadable, and controller-internal state may not be exposed at all. Record
everything readable without claiming that every observation can be written back.

Capture broadly, restore narrowly. A future experiment must add and validate only the restore steps
for the exact regions it changes. It must also refuse to begin until its required pre-change images
exist and verify. The supported `restore` command remains narrower on purpose: normal Dustfab
rooting does not change toc0 or the hardware boot areas, so rewriting them would add risk without
improving that rollback.

## Core qualification sequence

Run the applicable scenarios in this order. A factory reset does **not** make rooted firmware stock
again. The `stock-restore` scenario is the supported route back across that boundary; it reconstructs
the boot-critical stock set from recon rather than claiming to replay the entire eMMC.

| ID | Class | Starting state | What it proves | Expected result |
|---|---:|---|---|---|
| `host-smoke` | H0 | any | The selected package launches; its installed entry point reports this exact runtime version and its help works | clean exit |
| `research-baseline` | H1/H2 | stock reference robot | Full readable user area, both hardware boot areas, named partitions, metadata, and hashes are preserved before boot-chain research | manifest verifies; two off-host copies |
| `stock-recon` | H1 | stock | Real FEL discovery, correct DDR loader, fastboot enumeration, model/config read, and three-part recovery capture | recon marker plus valid recovery evidence |
| `legacy-root-adoption` | H1 | rooted by an older/manual flow, not yet in this workspace | Capture the current recovery evidence, explicitly identify its prior-root history, and choose leave-as-is | adopted rooted/Valetudo state; no flash attempt or firmware write |
| `adopted-root-backup` | H2 | `legacy-root-adoption` passed; robot booted and its AP is available | Verify the live robot identity and capture the current manifest-backed factory generation | new complete backup; Valetudo, firmware, identity, settings, and boot state unchanged |
| `recon-repeat` | H1 | stock, recon complete | A repeat adopts the same robot and refreshes identity without creating a duplicate | one robot, same identity |
| `first-root` | H3 | stock, image staged | Image/model/config/recovery gates and the exact timed flash sequence | rooted marker; robot reboots |
| `post-root-install` | H2 | rooted, no Valetudo | Robot-AP identity check, complete factory backup, binary install, key/DID repair, and reboot | Valetudo marker plus a new valid manifest |
| `implementation-fix` | H2 | rooted, Valetudo binary installed | Run `fix-impl` on the X40 (and on any other model whose autodetect fails); the live factory config must match the selected workspace before the implementation is written | identity gate and helper succeed; the robot's own config reads back pinned to the live model's implementation |
| `rooted-resume` | H2 | Valetudo running | A normal rerun skips FEL and flashing and returns to the UI path | no USB request or flash |
| `diagnose` | H2 | Valetudo running | SSH/HTTP diagnosis recognizes a healthy rooted robot | clean diagnosis |
| `valetudo-update` | H2 | older Valetudo running, or an adopted robot whose live version has not been recorded yet | Live model/config and HTTP version checks, downgrade refusal, robot-side SHA-256, atomic executable replacement, and reboot | target version in the UI, or a newer live version preserved; prior binary survives any pre-rename transfer failure |
| `stock-restore` | H3 | Valetudo running, off-host backups confirmed | Restore-kit derivation, A/B evidence checks, exact live identity, stock flash order, automatic-FEL watch, and resumable physical boot confirmation | stock boot; factory reset; restored-stock marker only after boot confirmation |
| `reroot-after-restore` | H3 | stock-restored | Bare auto refuses; explicit root `--force` performs a new deliberate rooting cycle | no automatic write; forced cycle succeeds |

The first RC should run the full sequence on the X40 Ultra reference robot. Repeat `stock-recon`
on every other physically available fastboot model because that is non-destructive and catches
loader, enumeration, identity, and model-table errors. Run `first-root` only when that particular
robot was already intended to be rooted.

## Key recovery

`rekey` is the way back in when a rooted robot no longer accepts your SSH key.
`/mnt/misc/authorized_keys` survives a root flash, so re-rooting can never install a new key, and
these scenarios are the only proof that either route works.

Run them in this order. The preview writes nothing, the SSH route writes one file, and only the USB
route rewrites a partition.

| ID | Class | Starting state | What it proves | Expected result |
|---|---:|---|---|---|
| `rekey-dry-run` | H1 | rooted; robot booted with its AP up and **already joined** | The SSH route resolves a key, reaches the robot, and reports what it would change | no state marker changes at all |
| `rekey-over-ssh` | H2 | rooted; **already joined** to the AP; the robot still accepts the serial-derived root password | Serial-derived login, key composition, and the written result confirmed over the AP | authorized-key marker recorded; no flash; rooted and Valetudo state unchanged |
| `rekey-over-usb` | H3 | rooted; intact identity-bound recovery evidence | The pristine `misc` is saved first, then `misc` is rewritten under the `oem dust` identity gate | authorized-key marker recorded; no uncertain-write marker; the robot accepts the new key |

Join the robot's AP **before** starting either Wi-Fi scenario. The phase would ask later, but the
qualification records which keys the robot accepted beforehand, and it can only do that while the
robot is reachable — so an unjoined start is refused before anything is written. A refusal at that
address is not the same thing: it proves a server is there, which is the genuine lockout these
scenarios exist to prove, and its empty baseline is a real answer.

Leave `DREAME_SSHKEY` unset for these scenarios: the conductor then generates a separate key for
each one under the robot's `bench-keys/` directory. An exported override is reused instead, and a
later write then fails the new-key check. The USB route records its marker before it
checks the result — after an OKAY flash the robot accepts the key whether or not the later AP probe
succeeds — so marker presence alone proves only that a write was attempted. Each write scenario
therefore requires both a changed marker and its own confirmation that the robot answers to the new
key; re-authorizing the key already in place cannot satisfy either.

`misc` also holds this unit's camera and lidar calibration, so `rekey-over-usb` refuses to start
unless intact identity-bound recovery evidence was already captured. Never erase `misc`.

There is deliberately **no** scenario that interrupts the `misc` write to exercise its recovery:
unplugging USB mid-write is on the never-test-on-hardware list above, and this is the partition
carrying that calibration. The interrupted-write recovery is proved off-hardware in
`tests/python/test_phase_rekey.py`, which is where those cases belong.

## Failure and interruption scenarios

These reproduce mistakes a normal user can make without intentionally damaging flash.

| ID | Class | Operator action | Required behavior |
|---|---:|---|---|
| `fel-not-entered` | H1 | Start recon without doing the PCB sequence; if it asks whether to repeat recon, answer YES; then cancel while it waits for FEL | no robot/recon completion marker; useful retry guidance |
| `fel-wrong-timing` | H1 | Perform the button sequence incorrectly once, then correctly | same run keeps watching and succeeds after retry |
| `usb-drop-recon` | H1 | **Stock robot only.** Unplug during the recovery *read*, never during a write | incomplete capture is rejected behind the refresh marker; any older good generation stays preserved; retry replaces it atomically |
| `ctrl-c-recon` | H1 | If recon pulls the recovery backup (no firmware-write history), press Ctrl+C while a `Pulling <name>.bin (n of N)` line is up; its first [y/N] question comes after the archive is published, which fails the scenario. If recon skips the pull (firmware-write history), press Ctrl+C at the first [y/N] question instead of answering. Always let the retry finish: until a recon finishes a pull, the refresh marker distrusts the capture, even an older complete one, so stock restore refuses it and root asks to flash without a backup | clean interruption; an interrupted pull leaves the refresh marker and the older published capture, with staging removed; rerun resumes without false completion |
| `terminal-loss-prompt` | H1 | Close the terminal at an ordinary question | tmux run survives, pending question is shown on rejoin |
| `wrong-model-root` | H1 | After `stock-recon` binds the campaign correctly, invoke `root` on that same robot with a different supported model selected | safety stop says the completed recon is not bound to the selected model, before any runner call; recon state and recovery artifacts unchanged |
| `wrong-robot-root` | H3 | Stage for robot A, attach robot B, stop before any write | live config mismatch stops before `oem dust` |
| `decline-flash` | H3 | Decline the final flash confirmation | successful cancellation and zero writes |
| `terminal-loss-root` | H3 | Close only the terminal client after the destructive sequence has visibly begun | tmux and signal masking carry the flash to completion; rejoin shows outcome |
| `wrong-robot-restore` | H3 | Select robot A's stock kit, attach robot B, stop before any write | live config mismatch stops before `oem dust` |
| `decline-restore` | H3 | Decline the stock-restore confirmation | durable kit may be prepared locally, but the robot receives zero writes |
| `terminal-loss-restore` | H3 | Close only the terminal client after the restore sequence has visibly begun | tmux and signal masking carry the restore to completion; rejoin shows outcome |
| `terminal-loss-after-restore-reboot` | H2 | Close the terminal after reboot is sent but before answering the stock-boot question | the pending observation resumes without another `oem dust` or flash |
| `restore-returns-to-fel` | H2 | Observe a post-restore automatic FEL fallback | no completion marker and no speculative alternate-generation flash; the durable attempt remains for inspection |
| `wifi-wrong-network` | H2 | Stay on the home LAN instead of joining the robot AP | the AP address is unreachable or rejected as not-Dreame; no SSH write |
| `wifi-drop-backup` | H2 | Nothing — the conductor severs the link itself | every interruption point leaves no partial generation, no premature Valetudo marker, and no staged binary on the robot |
| `ctrl-c-push` | H2 | Nothing — the conductor raises the interrupt itself | as above, for an interrupt rather than a lost link |
| `ssh-wrong-key` | H2 | Run it on its own with `DREAME_SSHKEY` naming an unrelated key for that one command. A campaign runs it only when it inherits a valid unrelated `DREAME_SSHKEY` and skips it otherwise, but exporting the variable for the session breaks the rekey scenarios | error names authentication/key problem without password fallback |
| `rekey-wrong-serial` | H2 | When the robot's serial is recorded and verified, the conductor enters an altered serial and then the correct one; otherwise enter a deliberately wrong serial, then the correct one. Either way, answer Yes to `Try another serial?` and approve the key write | the wrong serial is named as one cause and not-the-robot as the other; the same run re-asks; nothing is written until a login succeeds |
| `already-rooted-recon` | H1 | Force recon on a rooted robot | identity refreshes, but the pre-root recovery capture is not overwritten |
| `already-rooted-root` | H3 | Invoke root normally on a rooted workspace | it refuses/skips without provisioning or flashing; only explicit `--force` can reflash |
| `offline-cached-binary` | H2 | Fetch while online, then join the offline robot AP and resume | digest-bound cached Valetudo remains accepted |
| `multi-robot-selection` | H2 | Keep two robot workspaces and connect the non-selected unit; this invokes the write-capable `push` path, so confirm the intended non-selected bench robot is on the AP | config mismatch stops before backup or install |
| `rename-resume` | H2 | Rename a completed robot, then resume | identity, key, state, and backup association remain intact |
| `upgrade-resume` | H2 | Start on the prior stable, stop at a prompt, resume and finish that process, then upgrade and launch a fresh RC process | the RC migration is atomic and the existing data remain intelligible |
| `downgrade-readonly` | H0 | Open an RC-migrated workspace with the older stable | older release refuses the newer layout without modifying it |

Do not disconnect Wi-Fi or press Ctrl+C during `wifi-drop-backup` and `ctrl-c-push`. On real
hardware the whole factory backup lands in about 0.9 seconds, so a hand-timed interruption always
arrives after it, and interfering now competes with the injected one and can fail an otherwise good
run. The conductor drives the production phase unchanged and cuts it at each point in turn: the
three backup pulls, the binary copy, and the atomic rename.

`usb-drop-recon` is gated to a robot with no firmware-write history, and there is no way to give
that back. Recon skips the recovery pull entirely once a robot carries `rooted`, `restored-stock`,
`flash-attempt`, or `restore-attempt`, so on a written robot there is no transfer to unplug and
nothing to reject — the scenario cannot be satisfied, and before it was gated it simply failed a
healthy robot. Restoring to stock does not reopen it: `restored-stock` is write history too,
deliberately, because a restored flash is no more a trustworthy factory source than a rooted one.
Budget this scenario against a robot's one-time stock state, alongside `stock-recon` and
`first-root`.

The wrong-model probe runs against the campaign's OWN robot, and the harness makes the wrong
selection itself. You cannot make it by hand: selection loads the workspace's saved `model_key` and
ignores `DREAME_MODEL`, so a probe that asked you to choose the wrong model could never start. The
harness swaps to a confusable model (same DRAM, different model) for that one call, leaving the
workspace's binding on disk untouched.

It must not use a disposable workspace either: the gate being proven is `root` refusing a completed
recon bound to another model, and a fresh workspace has no completed recon at all, so it would stop
one check earlier and prove nothing about this one. The stop happens before the first runner call,
so the robot is never touched and no state is written.

```bash
DREAME_ROBOT=x40 dreame-valetudo bench run wrong-model-root
```

**What this scenario does not cover.** It proves the model binding cannot be *changed* between recon
and root. It cannot prove the tool detects a model chosen wrongly and then used consistently: first
hardware contact established that the FEL stage1 payload is a generic Allwinner U-Boot gadget
reporting `model: not supported`, so the bootloader cross-check finds nothing on any fastboot model
and cannot contradict the operator. The compensating controls for that threat are the physical-label
confirmation in `hazards.py` for the brick-risk look-alikes (R2338/R2338H, L20) and, for those
models, a hard stop when a non-interactive run cannot get a positive hardware-revision match. Record
that residual risk in the campaign rather than treating this scenario as covering it.

## Platform and package matrix

Hardware behavior and packaging behavior are separate dimensions. Do not reflash the robot merely
to test another installer. Once the robot is rooted, use H0/H2 scenarios for package coverage.

CI installs, upgrades, exercises, and removes the amd64 `.deb` and `.rpm` across the Linux matrix
above. It also builds the production Homebrew formula from the exact source tarball and installs,
tests, and removes it in Linuxbrew. Those checks prove dependency resolution, package ownership,
the installed entry point and helpers, and backup preservation. The source tarball is separately
inspected for its exact payload, installed into an isolated Python environment, exercised, and
uninstalled on every CI run. Tag builds execute the exact `.deb` on both amd64 and arm64, while each
native macOS release leg installs and removes both the Homebrew formula and its signed `.pkg`.

Pre-merge containers cannot prove host USB permissions, a physical udev event, or communication
with a robot. The table below keeps those as explicit RC evidence instead of treating package smoke
tests as hardware passes.

| Platform/channel | Minimum RC evidence |
|---|---|
| macOS Apple Silicon `.pkg` | install on a Mac without Homebrew libraries; H0, H1, H2; uninstall leaves backups |
| macOS Apple Silicon Homebrew RC | H0, H1, H2; stable-to-RC and RC-to-stable switch |
| Debian/Ubuntu amd64 `.deb` | install/upgrade/remove, udev access, H1 and H2 |
| Debian/Raspberry Pi arm64 `.deb` | SSH terminal-loss behavior, udev access, H1 and H2 |
| Fedora/openSUSE RPM | install/update/remove guidance, udev access, H1 and H2 |
| source checkout | H0 and H1 with system dependencies documented exactly |

## Release acceptance

An RC is eligible for stable promotion only when:

1. All normal CI jobs are green for the exact RC commit.
2. The published RC assets install and report the expected version.
3. Every applicable core scenario completes on the X40 reference robot. Any RC that adds or changes
   restore must complete `stock-restore` and `reroot-after-restore`; any other flash-changing RC must
   complete the full stock-to-Valetudo sequence. Only an explicitly non-flash-changing RC may use a
   previously rooted X40 and the applicable H0/H2 subset.
4. Every applicable safe failure scenario has a saved pass/fail report and no unexplained result.
   A skipped scenario requires a written waiver naming the reason, residual risk, and who accepted
   it; absence of an attempt is not a pass.
5. Recovery and factory backups produced on hardware validate and have an off-host copy.
6. No shareable report or log contains robot credentials.
7. Any failure is reproduced off-hardware before a fix is accepted, whenever a deterministic seam
   can represent it.

The bench report is evidence about one physical combination, not a universal claim. README model
status changes to Verified only after that exact model completes the end-to-end root and Valetudo
installation flow.
