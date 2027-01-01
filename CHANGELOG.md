# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project adheres
to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

- The Homebrew smoke test tries its package install again when Ubuntu's server is in the middle of an update (#401).
- A recovery backup that an older version left blocked after a Ctrl-C is usable again. On every start the tool compares it with the fingerprints recorded when it was captured, and unblocks it only if all its files match and no replacement had begun. A robot with firmware-write history had no way out of this before (#360).
- The macOS checks also run when the job that decides whether they are needed fails. They were skipped then, which let a pull request merge without them (#398).
- Pull requests merge through the merge queue: label a green PR `merge-queue` and the queue tests it on top of `main` and merges it (#373).
- CI and both macOS checks run on `gitea-mq/**` pushes, and Renovate labels eligible patch, minor and digest updates `merge-queue` (#371).
- CI works again on the current runner image and ShellCheck: the Python 3.11.0 floor jobs run in the official python:3.11.0 image through `packaging/run-in-floor.sh` (setup-python has no 3.11.0 build for Ubuntu 26.04), the repo's own scripts no longer pipe into `grep -q` (SC2337), `ci.yml` is re-copied from the standard, and the vendored standard moves to v0.3.2, which carries the fixed shared scripts (#366).
- A Ctrl-C during recon's recovery pull now leaves the older capture trusted, as a failed pull does; one during the final renames still marks the capture incomplete, and a later failed pull no longer clears that mark (#357).
- The `usb-drop-recon` bench scenario now expects recon's failed-pull state (older capture kept and trusted, nothing new published) instead of the refresh marker (#358).
- The vendored release scripts are executable again, matching the standard (project-rules#159; #344).
- Recon recognizes a robot recorded under the old dustbuilder payload, whose config value differs from Dustfab's after the first bytes, and re-records it instead of refusing it as a different robot. The old value is kept in `recon/config-history.txt`, the payload that reported each value is recorded so a differing value under the same payload still stops, and re-recording clears the completed-recon and staged-image markers so the image is rebuilt (#345).
- HARDWARE-TESTING.md matches the current bench runner: homebrew-rc campaign example, generated bench keys, the exact operator steps for `fel-not-entered`, `ctrl-c-recon` (on a robot that pulls the recovery backup, interrupt during the pull rather than at the first question), `ssh-wrong-key` and `rekey-wrong-serial`, and the failure table is one table again (#346).
- issue-archive calls project-rules' shared workflow instead of carrying a copy of the job and script (#340).
- FEL loading no longer runs sunxi-fel's secure-boot workaround, after which the current Dustfab payload never reached fastboot (#325).
- The CI and AI review callers hand the owner's read-only `PROJECT_RULES_TOKEN` to the shared jobs, which will read the owner's private `.project-rules` manifest (SisyphusMD/project-rules#143).
- CI and AI review call project-rules' shared workflows instead of carrying copies of the jobs (#335).
- Run the gate scripts and the rules from project-rules main instead of this repo's copies (copies drift) (#333).
- Bring the AI review copy up to project-rules 72f8fcc (an answer cut off while still reasoning is asked once more under the answer schema) (#328).
- The Homebrew caveats name both first-run downloads (the stage 1 boot package as well as Valetudo) (#322).
- Bring the AI review copy up to project-rules 64b857c (connect retry, malformed-answer re-ask, pinned checkout) (#319).
- Use Forgejo for CLI update checks and the Homebrew tap (#306).

- Send Homebrew formula and bottle updates through verified tap PRs. (#302)

- Prepare stable releases through a pull request and publish the exact merged commit. (#297)

- Forgejo pull requests get the standard project checks and a private vulnerability reporting
  address is listed in `SECURITY.md`.

- The macOS package is now tested on macOS 15 and macOS 27 before each release (previously
  macOS 15 and 26).

- The `.deb` and `.rpm` ship a man page (`man dreame-valetudo`), with the licence and README under
  `/usr/share/doc/dreame-valetudo`.

- `dreame-valetudo uninstall` exits non-zero when a removal fails, and repeats any steps left to do
  by hand at the end. As root it no longer needs `sudo`, which containers and minimal servers
  often lack.

- Intel Macs are no longer supported: no Intel `.pkg` from this release on. v0.2.1 was the last
  stable release with one.

**The release where a lost SSH key stopped meaning a reflash.** `rekey` gets you back into an
already-rooted robot, and `restore` returns a fastboot robot to stock firmware.

### Added

- `rekey` authorizes your SSH key on an already-rooted robot over USB. Firmware and calibration are untouched.
- `rekey --over-ssh` does the same over the robot's own Wi-Fi, with no cable and nothing flashed.
- `restore` returns a fastboot robot to stock firmware from your capture, leaving toc0 and data alone.
- A robot rooted by an older or manual method can be adopted with no reflash, then backed up and updated.
- Runs survive closed terminals and dropped SSH. Re-running rejoins the run.
- RPM packages for Fedora, RHEL 8 to 10 and openSUSE, plus an `uninstall` command.
- Setup saves the serial from the label under the dustbin, so a lost key never means turning the robot over.
- DustBuilder guidance is written per model and stamped with the date it was last verified.
- `bench` runs recorded hardware test campaigns against the real production phases.

### Changed

- All persistent files now live under `~/dreame-valetudo/`. Existing layouts migrate automatically.
- Recon records the model, and rooting refuses to flash unless it matches.
- A robot whose recon ran under 0.2.x carries no model record. Run `recon --force` before rooting it.
- Recon writes a portable `dreame_recovery_backup.zip` from the three-slice capture.
- Adopting an already-rooted robot now says an uploaded key will not take effect, and points at `rekey`.
- Linux packages start faster, installing as a directory instead of unpacking on every run.
- Release packages require glibc 2.28 or newer.
- The X40 Ultra, X30 Ultra and L10s Pro Ultra Heat R2338 are marked hardware verified.
- openSUSE Leap 15.6 is now listed as the minimum supported version. It was already tested; the table understated it.
- The published `.rpm` is now installed and run on the oldest maintained Fedora, which the support table already promised.
- Stage 1 now comes from Dustfab, one package per model, because builder.dontvacuum.me is gone. The first run after upgrading downloads it again.
- Recon and `rekey` select each flash slice with `oem stage<n>` before reading it, the first included, as Valetudo's current guide does.
- The image step walks you through Dustfab's build form, and a rejected config through that model's Dustfab check page. The old DustBuilder voucher, e-mail and support-mail steps are gone.
- The image step picks up Dustfab's `.tar.gz` FEL package, waits until the download has finished, and stages only the files a flash uses. A build that includes `dtbo.img` is refused, because the tool does not flash it yet. A DustBuilder zip you already downloaded still works.
- The "last verified" date shown beside those steps now comes from the release that shipped them, which checks every Dustfab page first. A weekly job still reports drift.
- `verify-forms` exits 3, not 1, when Dustfab cannot be reached. A changed page still exits 1.

### Fixed

- Installing Valetudo and capturing a factory backup work again. Both checked a file no Dreame robot has.
- USB work no longer needs the internet, which the robot's own Wi-Fi does not have.
- Answering "continue?" after a failure retries that command instead of running the whole setup chain.
- Destructive work binds model, image, config, robot and backup together before writing.
- Interrupted work no longer leaves partial state that could authorize a later write.
- Closing a terminal or pressing Ctrl+Z during a flash no longer interrupts the write.
- Robot SSH no longer falls back to a password or to unrelated agent keys.
- `rekey --over-ssh` confirms the robot answers as Valetudo before using the serial-derived password.
- `rekey --over-ssh` asks first when the serial does not match the selected robot.
- `rekey` over USB no longer announces a reboot it never confirmed.
- Release candidates are told when a newer candidate is out, and how to move to it.
- A refused serial names the likelier cause first, and no longer forgets the serial you saved.
- `fix-impl` no longer reports the web UI as down when authentication is simply turned on.
- An unreachable robot AP now names the usual cause: a VPN holding the robot's address.
- Downloads and transfers time out instead of hanging, and a cached Valetudo works on the offline AP.
- Shareable logs redact robot names, credentials, keys and flash tokens.
- macOS packages bundle the FEL runtime libraries.

## [0.2.1] - 2026-07-24

- **fix**: decrypting the recovery backup no longer fails on an in-use robot. The three flash slices
  share one keystream, but 0.2.0 recovered it from each slice on its own — which only works for the
  sparse boot slice, so the dense rootfs/userdata slices of a robot with real maps and logs failed
  with "keystream recovery failed". They're now decrypted together, the sparse slice anchoring the
  shared keystream for the dense ones; re-running fills in any slice a prior run left behind. The
  sealed `.bin` dumps and the recovery `.zip` were always preserved, so nothing was ever lost.
- **fix**: the shareable run log now includes first-run workspace migration. Migration runs before
  the log can be created (the log lives inside the folder it sets up), so its output — including any
  problem it reported — was previously missing from the log; it's now captured and replayed in. The
  recovery-backup slice names (`dustx100`/`101`/`102`) stay readable in the log instead of being
  redacted as credential-shaped, so a shared log shows which slice a step refers to.

## [0.2.0] - 2026-07-24

- **ux**: the terminal output is redesigned for readability — long operations show a live spinner
  with elapsed time instead of minutes of silence, phase headings show where you are in the
  journey, output from the robot is set off from the tool's own messages, text wraps to your
  terminal, and the long walkthroughs pause between chunks instead of printing everything at once.
  Respects `NO_COLOR`; piped output stays plain.
- **change**: everything the tool creates now lives under one `~/dreame-valetudo/` folder — `work/`
  (working files) and `backups/` (your factory un-brick backups). Upgrading migrates your old files
  into it automatically on first run (or run `dreame-valetudo migrate`); uninstalling never touches
  your backups.
- **feat**: name your robots — spaces and capitals are kept — and manage them with
  `dreame-valetudo rename`, `forget`, and `clean` (each picks from a list if run with no name).
  Re-running `recon` on a robot you've already set up reuses it instead of making a duplicate, and
  you can name the very first robot right away.
- **feat**: every factory backup now carries a `manifest.json` describing what it is, and backups
  are identified by hardware — renaming a robot updates its backups automatically.
- **feat**: running `recon` on a robot you've already reconned offers to refresh it, instead of only
  hinting at `--force`.
- **ux**: when a model doesn't expose a serial over fastboot (e.g. the X30), the `check.builder`
  rescue block flags that it's expected rather than a missing field to chase down.
- **change**: the recon disaster-recovery backup is now called the "recovery backup" throughout —
  the `recon --no-samples` flag is now `--no-recovery-backup`, and the on-disk `dreame_samples.zip`
  is renamed to `dreame_recovery_backup.zip` for you on upgrade.
- **feat**: your recon recovery backup is decrypted on upgrade into a compressed, readable stock
  image (the sealed originals are kept), so it's usable locally instead of an opaque blob. Guarded by
  a free-space check; skip it with `DREAME_NO_DECRYPT=1`.
- **feat**: on upgrade the tool prints what changed since the version you last ran (from the bundled
  changelog) — once, then stays quiet.
- **feat**: a best-effort, once-a-day check notes when a newer release is out and prints the right
  upgrade command for how you installed it. It fails silently offline; opt out with
  `DREAME_NO_UPDATE_CHECK=1`.
- **fix**: logs you're invited to share no longer leak identifying secrets — `diagnose` no longer
  records your robot's device key, and the run log now redacts the identifying flash token that
  previously slipped the scrubber.
- **feat**: on Linux, `sudo dreame-valetudo install-udev` sets up sudo-less USB access in one command
  (macOS needs nothing; the `.deb`/`.rpm` still do it automatically at install). If it isn't set up,
  the tool now stops up front with that exact reminder, instead of failing later with a cryptic USB
  permission error.
- **feat**: a Fedora/RHEL/openSUSE `.rpm` is now published alongside the `.deb` — same self-contained
  bundle, and it sets up sudo-less USB access automatically at install too.

### Dependencies

- chore(deps): update dependency hypfer/valetudo to v2026.07.0
- chore(deps): update actions/setup-python action to v7
- chore(deps): update actions/checkout action to v7.0.1

## [0.1.1] - 2026-07-22

- **feat**: after you submit to the dustbuilder, `image` now checks in — if the build was rejected
  with `Error: unknown config value` (the robot isn't auto-recognized yet), answer "no" and it
  prints exactly what `check.builder.dontvacuum.me` needs: the `get_staged` image to upload plus the
  device serial / config / toc0hash / toc1hash values and the model, then stops cleanly so re-running
  resumes. `recon` now records serialno/toc0hash/toc1hash alongside the config so those values are
  filled in for you (it falls back to the `fastboot getvar` command for anything it couldn't read).
- **ux**: the steps only a human can do — the FEL button sequence, powering the robot OFF, and
  unplugging the USB / removing the Breakout PCB — are now shown as a highlighted ACTION banner so
  they don't get lost in the scrolling output. The FEL sequence now spells out powering the robot
  OFF first, and the "factory-reset it first if it ever touched the Dreame / Mi Home app" note is
  highlighted up front.
- **docs**: the Homebrew install steps now include the one-time `brew trust sisyphusmd/tap`
  (Homebrew 6.0+ refuses to load formulae from an untrusted third-party tap).

## [0.1.0] - 2026-07-17

A guided, idempotent, one-command tool to root supported Dreame robot vacuums and install
[Valetudo](https://valetudo.cloud), on macOS or Linux.

- Roots the Allwinner MR813 "gen3" **fastboot family** from one script (X40 Ultra & Master,
  X30 Ultra, L40 / L20 Ultra, L10s Ultra, L10s Pro Ultra Heat R2338/R2338H, D10s Pro / Plus,
  W10 Pro, Mova S20 Ultra / P10 Pro Ultra); older UART-shell models get a guided manual walkthrough.
- **Non-destructive recon first**: Phase 1 exercises the whole USB path at zero brick risk, and a
  full factory/identity backup is taken before any change.
- Auto-detects the FEL device, checksum-pins every download, runs an OKAY-checked flash, and installs
  Valetudo over SSH; stops only for the three steps a script can't do (FEL buttons, web build, go/no-go).
- Handles the known post-root gotchas: negative-`deviceId` repair and secure-storage miio-key
  restore (both automatic in `push`), plus `fix-impl`, `fix-wifi`, and a `diagnose` pass.
- Guided SSH key setup: pick an existing key or generate a dedicated one; the public key is staged
  to a non-hidden path for the dustbuilder upload, and a generated key is kept with the backup.
- Writes a **scrubbed, shareable run log** per invocation (`~/dreame-valetudo-work/logs/`) — the
  console narrative plus external commands, exit codes, and per-command timing, with home paths,
  identity values, device IDs, and keys redacted — so a failed run can be reported safely, and a
  successful flash records its margin against the robot's watchdog (`DREAME_NO_LOG=1` opts out).
- Runs on Apple Silicon, where Google's `fastboot` can't see the gadget: one libusb fastboot client
  on every OS. Idempotent and multi-robot; each robot resumes where it left off.
- Installs four ways (Homebrew for macOS + Linux, a Debian `.deb`, a signed + notarized macOS `.pkg`,
  a plain tarball), each self-contained. Valetudo binary pinned and SHA-256 verified.