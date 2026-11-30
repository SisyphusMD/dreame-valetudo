# #359 fix(recon): leave a failed pull's state after a Ctrl-C or USB drop mid-pull, and bench it

- Kind: pull, state: closed, by cody, created 2026-11-30T01:47:51-08:00
- Labels: risk:backup; milestone: none
- refs/pull/359/head -> main, merged: True

Closes #357
Closes #358

**#357: Ctrl-C during recon's recovery pull.** Recon sets the refresh marker before it pulls a new capture. A failed pull cleared it again, but a Ctrl-C passed straight through, leaving the marker set, so root and stock restore refused the intact older capture until a later recon finished a pull.

Now a Ctrl-C that lands while staging is prepared or the capture is still being pulled or flushed (before any publish rename starts) leaves the state a failed pull leaves: the marker comes back off, staging is removed and the older capture stays trusted. A Ctrl-C once renaming has started keeps the marker, since the capture on disk may mix two generations. A marker that was already set when recon started (an earlier refresh that stopped mid-rename or before its provenance was published) is no longer cleared by a later failed or interrupted pull; that pull records `backup=missing` instead of trusting a possibly mixed capture.

The `ctrl-c-recon` conductor now requires that interrupt to leave the capture on disk unchanged (no refresh marker or partial slice left) and staging removed, before the retry can hide either. It also accepts a completion marker cleared because recon re-recorded the config for a new payload (#345), but only when `config.txt` now holds a valid, different value for the same robot and no completion marker was written. The operator guidance in `bench.py` and HARDWARE-TESTING.md drops the "do not abandon the retry" warning, which no longer applies.

**#358: `usb-drop-recon` verdict.** The conductor required `backup=missing` plus the refresh marker after the dropped read. Recon clears that marker on purpose after a failed pull, so on hardware the scenario could not pass. It now requires recon's failed-pull state: the recovery artifacts unchanged (nothing published, no marker left), staging removed, and `backup=obtained` when a valid older capture existed (`missing` otherwise). A read that actually completed fails because the archive or provenance changed. Since `backup=obtained` now also describes a kept older capture, the retry must write a new provenance file to count as completed (compared by file identity, since re-reading an unchanged flash reproduces the provenance byte for byte). The evidence keys `interrupted_capture_rejected` and `incomplete_generation_marker_observed` become `dropped_capture_discarded` and `older_capture_kept`.

**Tests.** New phase-level recon tests: a runner raising KeyboardInterrupt on `get_staged` (fails on main: the marker stays set), one during the pre-rename flush and one on the second publish rename (marker kept; the following failed pull fails on main because it clears the marker), and a runner failing `get_staged` mid-pull with and without an older capture (pins the behaviour #358 relies on). Conductor tests reject a completed re-pull, a leftover marker, leftover staging and an older capture recorded as missing, and cover the re-recorded-config allowance on both sides.


## cody, 2026-11-30T01:48:14-08:00

Labelled `risk:backup` after the review started: this change decides when the recovery capture is trusted after an interrupted or failed pull. Please re-review on the high-risk route.

## forgejo-actions, 2026-11-30T01:48:55-08:00

<!-- ai-review -->
**AI review** of `32d5521cc7`: Well-structured fix for #357 and #358: a new `_InterruptedBeforePublish` exception cleanly separates a Ctrl-C before any publish rename (safe to clear the refresh marker) from one during/after renames (must keep it), the `stale_refresh` flag correctly prevents a later failed pull from clearing a marker left by a prior interrupted rename, and the bench conductors now match recon's actual failed-pull state. Tests are thorough and cover every new branch including the stale-marker interaction.

No findings.

Disagree? Reply on this PR with your reasoning; the reviewer re-reads every reply.
<!-- ai-review-state W10= -->
