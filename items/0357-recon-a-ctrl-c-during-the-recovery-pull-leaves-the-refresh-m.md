# #357 Recon: a Ctrl-C during the recovery pull leaves the refresh marker set, so root and restore refuse the older good capture

- Kind: issue, state: closed, by cody, created 2026-11-29T18:14:21-08:00
- Labels: type:bug; milestone: none

Found reviewing the ctrl-c-recon guidance in PR #349 (bench doc refresh, Refs #346).

Recon writes the recovery-capture refresh marker (`begin_recovery_refresh`, `phases/recon.py` around line 408) before it stages a new pull. When the pull errors (`pulled is False`), recon clears the marker again, because the replacement never left staging and any older capture on disk is untouched; leaving it set would make root and stock restore refuse a complete, proven un-brick copy.

A Ctrl-C during the pull reaches the same physical state by another route: `_capture_recovery_into` catches only `Exception`, so `KeyboardInterrupt` passes through, and `_pull_recovery_backup_unprotected`'s `finally` only removes staging. The marker stays, and root (`phases/root.py` `_has_recovery_backup`) and restore (`phases/restore.py` around line 883) refuse the older capture until a later recon finishes a pull.

Plan: clear the marker when the interrupt lands before the first rename in `_publish_recovery_capture`, and keep it set for an interrupt inside the rename loop (a genuinely mixed generation). Pin both cases with phase tests (a runner that raises KeyboardInterrupt on `get_staged`, and one during publish). Then shorten the ctrl-c-recon "do not abandon the retry" guidance in bench.py and HARDWARE-TESTING.md.

## cody, 2026-11-29T18:20:32-08:00

Related, suspected (qx review of PR #349): with the ctrl-c-recon interrupt now during the pull, it lands after _record_config. When that recon re-records the config (the #345 payload-change path), _record_config clears the recon completion marker, so _recon_interruption_failures reports 'recon completion state changed during the interrupted run': ctrl-c-recon calls it without allow_recon_invalidation=True, unlike usb-drop-recon. Fix with the rest of this issue: pass the flag when the marker cleared because the config was re-recorded, or say in the guidance that a run printing the re-recorded-config notice cannot be this scenario.

## cody, 2026-11-30T01:29:43-08:00

In progress: #357 and #358 are being worked together on branch fix/357-recon-interrupt-marker.

## cody, 2026-11-30T01:59:38-08:00

Status: fixed in PR #359 (head 32d5521, all checks green, AI review no findings), not yet merged. A Ctrl-C before the first publish rename (staging setup, pull or flush) now leaves the failed-pull state: marker cleared, staging removed, older capture trusted. A Ctrl-C once renaming starts keeps the marker, and a marker already set when recon starts is no longer cleared by a later failed or interrupted pull (that pull records backup=missing). ctrl-c-recon accepts a completion cleared by a re-recorded config only when config.txt holds a valid, different value for the same robot and no completion was written; it also now requires the capture unchanged and staging gone after the interrupt. The do-not-abandon guidance is gone from bench.py and HARDWARE-TESTING.md. Next: merge; first hardware evidence is the next ctrl-c-recon run.

## cody, 2026-11-30T02:06:51-08:00

Status (Focus day planner): PR #359 merged at 9fb38439 (closes #357 and #358), ancestry verified. Not released: both bench scenarios need a hardware run on a build with this change, and earlier ctrl-c-recon passes predate the stricter verdict, so the release is for Cody. The question of robots already holding an old marker is #360. The repo had no risk:* labels; project-rules bootstrap created them during this work.
