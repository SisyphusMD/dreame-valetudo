# #358 Bench: usb-drop-recon expects the refresh marker that recon clears after a failed pull

- Kind: issue, state: closed, by cody, created 2026-11-29T18:14:21-08:00
- Labels: type:bug; milestone: none

Found reviewing PR #349 (bench doc refresh, Refs #346); not yet seen on hardware, since usb-drop-recon has not run in the rc.54 campaign.

The usb-drop-recon conductor (`bench.py` around line 2640) passes only when, after the dropped read, recon's backup state is `missing` and `RECOVERY_REFRESH_FILE` is still present, and HARDWARE-TESTING.md says the capture is "rejected behind the refresh marker".

But a dropped cable makes a `fastboot get_staged` call fail, `_capture_recovery_into` turns any `Exception` into `False`, and the `pulled is False` branch in `phases/recon.py` (around line 461) clears the refresh marker on purpose (and sets `backup=obtained` when an older capture is valid). So on real hardware the conductor's check looks unpassable: the scenario would record a failure for exactly the behavior recon was designed to have. Only a stubbed `recon` covers this in `tests/python/test_bench.py`.

Plan: confirm with a phase-level test (runner failing `get_staged` mid-pull) what state recon leaves, then align the conductor's verdict and the doc row with recon's intended behavior (staging discarded, older capture kept and trusted, no new generation published), rather than the marker.

## cody, 2026-11-30T01:29:44-08:00

In progress: #357 and #358 are being worked together on branch fix/357-recon-interrupt-marker.

## cody, 2026-11-30T01:59:38-08:00

Status: fixed in PR #359 (with #357; head 32d5521, all checks green, AI review no findings), not yet merged. New phase tests confirm what recon leaves after get_staged fails mid-pull: staging discarded, refresh marker cleared, nothing published, backup=obtained with a valid older capture (missing without one). usb-drop-recon now checks exactly that, and requires the retry to write a new provenance file. The HARDWARE-TESTING.md row says the same. The evidence key incomplete_generation_marker_observed is replaced by older_capture_kept (dropped_capture_discarded replaces interrupted_capture_rejected). Next: merge; first hardware evidence is the next usb-drop-recon run on a stock robot.

## cody, 2026-11-30T02:06:51-08:00

Status (Focus day planner): PR #359 merged at 9fb38439 (closes #357 and #358), ancestry verified. Not released: both bench scenarios need a hardware run on a build with this change, and earlier ctrl-c-recon passes predate the stricter verdict, so the release is for Cody. The question of robots already holding an old marker is #360. The repo had no risk:* labels; project-rules bootstrap created them during this work.
