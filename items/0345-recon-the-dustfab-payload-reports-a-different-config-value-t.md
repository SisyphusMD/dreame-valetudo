# #345 recon: the Dustfab payload reports a different config value than dustbuilder did for the same robot

- Kind: issue, state: closed, by cody, created 2026-11-28T11:20:17-08:00
- Labels: status:ready, type:bug; milestone: none

On rc.53, a recon run on the already-rooted X40 Ultra "Downstairs Vacuum" stopped with "SAFETY STOP: this robot dir is d97c4de6f64818765e2faf9f14309818 but the connected device is d97c4de6f6481876621d11c8171dddb0 — different robot."

It is the same robot: the only X40 on the bench. The stored value came from the July 14 recon, which used the old dustbuilder stage1 payload. Today's value comes from the current Dustfab payload. The first 16 hex characters match, and the last 16 differ.

So the `getvar config` value appears to depend on the payload, not only on the robot. Three things follow from that:
- Every robot whose workspace was recorded under the old payload now fails the identity check, so recon, rekey, restore and the pre-flash cross-check all refuse it.
- Manifests and backup directory names keyed on the old value no longer match the robot.
- Dustfab builds against the value its own payload reports, so for a new robot the cross-check is consistent.

To find out first: what the two halves of `config` are (the first may be the chip ID and the second something the payload derives), whether the new value is stable across boots, and which half Dustfab's image actually binds to. Then decide how the identity check should treat a robot recorded under the old payload: accept a matching prefix with an explicit migration, or re-record it with confirmation.

Run log on the MacBook Air: ~/dreame-valetudo/work/logs/run-20261128-111705-804196.log. The FEL to fastboot handoff itself worked (#325).

## cody, 2026-11-28T11:24:30-08:00

Status: filed today from the rc.53 bench run. Not started. Next: find out what the two halves of the config value are and how stable the new value is, then fix the identity check. This blocks the bench campaign (#346).

## cody, 2026-11-28T11:28:38-08:00

Findings, 2026-11-28:

- The back half does not drift between sessions. Under the old dustbuilder payload the D10S Plus read the same full 32-hex value on Jul 31 (recovery provenance) and in at least three FEL sessions on Aug 19 (recon's full-equality check passed each time and config.txt kept the same value). So the change on the X40 comes from the payload, not the session.
- That makes docs/research 02 and 13 ("back half drifts per session, never pin the full config") wrong, and root.py's comment right to keep full equality on the flash gate. The research lines get corrected in the fix PR.
- What the robot actually binds to: the flash token and the staged image's check.txt use only the first 4 bytes (8 hex), and those still match. Dustfab is given the full value pasted from recon, so the X40 needs its config re-recorded before any new build.
- Already on the 8-hex prefix (same_robot_config): rekey, restore, recovery provenance. On full equality: recon's prior-record check and its duplicate-dir lookup, and root's flash gate.

Proposed fix: recon treats a stored value with the same 8-hex prefix and a different tail as a robot recorded under the old payload. It keeps the old value on file, re-records the new one, and says so. Root's gate stays full 32-hex, against the re-recorded value. Open question for Cody: migrate automatically with a notice, or require a typed confirmation first.


## cody, 2026-11-28T11:43:25-08:00

Decision (Cody, 2026-11-28): re-record automatically with a notice, "yes if thats safe and robust". Fix in PR #347: prefix match plus recorded payload digest as evidence, old value kept in recon/config-history.txt, recon and image markers cleared on re-record, root gate unchanged at full 32-hex. Next: merge once CI is green, then cut an rc.

## cody, 2026-11-28T13:33:31-08:00

Status: fixed by PR #347, merged to main (78611f1) 2026-11-28 13:3x PT; rc.54 dispatched from it. Hardware proof comes from the X40 recon in the #346 campaign.
