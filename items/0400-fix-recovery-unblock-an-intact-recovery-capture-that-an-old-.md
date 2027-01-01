# #400 fix(recovery): unblock an intact recovery capture that an old Ctrl-C left marked (a rooted robot had no way to clear it, #360)

- Kind: pull, state: closed, by cody, created 2026-12-31T04:26:57-08:00
- Labels: merge-queue; milestone: none
- refs/pull/400/head -> main, merged: True

Closes #360.

There was a dead end. Before #357, a Ctrl-C during the backup pull left the refresh marker on the older, intact capture. Only a new pull cleared it, and once a robot has firmware-write history, recon keeps its capture and never pulls again. Building a stock restore kit then refused the capture and told the operator to re-run recon, which could not help. A restore kit built earlier kept working.

**On every start** the tool now drops such a marker, but only if all of this holds:

- No replacement had begun. From this version on the marker says so itself, written just before the first file is replaced. Markers from older versions cannot say it, so recon must also have recorded `backup=obtained`; a missing or cleared record keeps the marker. Recon used to guess `obtained` from the files alone when its record was gone; with the marker present it now records `missing`.
- The three sealed dumps, and the copies in the zip, have the hashes recorded when they were captured.

Anything that cannot be read keeps the marker and does not stop the start. Whose capture it is and whether it is stock firmware are still checked where they were.

The first rule matters for the stock question: an identical second pull answered with No, whose record then failed to save, would otherwise bring back the older Yes. A test covers it.

**Left open:** with an older version, a crash in the moment between that No and saving it, after an identical pull, looks the same as the Ctrl-C this fixes.

The refusal no longer sends the operator of a robot with firmware-write history back to recon. A capture that stays marked with matching state is hashed again on every start, about 1.2 GB.

Not tried on a real robot.


## forgejo-actions, 2026-12-31T04:27:44-08:00

<!-- ai-review -->
**AI review** of `8dae14ae78`: Well-structured fix for the #360 dead-end: a startup self-heal step verifies an intact capture against its recorded provenance and clears a stale refresh marker, with a new 'publishing' marker state so a new pull never downgrades the more conservative signal. Tests are thorough (20+ damage scenarios, the stock-firmware regression, the rooted-robot dead end, pipe/FIFO edge cases, deep-nesting RecursionError). No blocking issues found.

No findings.

Disagree? Reply on this PR with your reasoning; the reviewer re-reads every reply.
<!-- ai-review-state W10= -->
