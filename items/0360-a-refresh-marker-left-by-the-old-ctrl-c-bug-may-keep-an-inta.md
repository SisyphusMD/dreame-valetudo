# #360 A refresh marker left by the old Ctrl-C bug may keep an intact recovery capture refused

- Kind: issue, state: closed, by cody, created 2026-11-30T02:06:40-08:00
- Labels: status:in-progress; milestone: none

Found while fixing #357 (PR #359). Before that fix, a Ctrl-C during recon's recovery pull left the refresh marker set, so root and stock restore refuse the older, intact capture. After #359 only a recon that completes a pull clears a marker that was already set when it started.

Question to settle: can a robot be left with that old marker and no path that clears it? For example, a robot that hit the old bug and was then rooted with `--no-recovery-backup`, or one that never runs recon again. If so, its intact capture stays refused when stock restore is most needed.

Done means: either a test or a code reading showing every such robot has a path back (and the operator is told it), or a fix that offers one, such as recon verifying the existing capture against its provenance and clearing a stale marker when every artifact matches.


## cody, 2026-12-31T04:37:40-08:00

December 31, 4:39 AM PT. Fixed in PR 400, merged at 4:37 AM. The answer to the question here was yes: a robot with firmware-write history had no way to clear the old marker, and the refusal told its operator to re-run recon, which could not help.

Every start now clears such a marker, but only when recon recorded the backup as obtained, no replacement had begun, and the three dumps and the zip match the hashes recorded at capture. Anything else stays refused, and the message no longer relies on recon.

- One case cannot be told apart: with an older version, a crash between answering No to the stock question and saving it, after an identical second pull.
- Not tried on a real robot. It reaches users with the next release.

Written by an assistant session on Cody's behalf.
