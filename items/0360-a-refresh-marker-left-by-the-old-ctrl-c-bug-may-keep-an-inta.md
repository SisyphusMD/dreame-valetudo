# #360 A refresh marker left by the old Ctrl-C bug may keep an intact recovery capture refused

- Kind: issue, state: open, by cody, created 2026-11-30T02:06:40-08:00
- Labels: none; milestone: none

Found while fixing #357 (PR #359). Before that fix, a Ctrl-C during recon's recovery pull left the refresh marker set, so root and stock restore refuse the older, intact capture. After #359 only a recon that completes a pull clears a marker that was already set when it started.

Question to settle: can a robot be left with that old marker and no path that clears it? For example, a robot that hit the old bug and was then rooted with `--no-recovery-backup`, or one that never runs recon again. If so, its intact capture stays refused when stock restore is most needed.

Done means: either a test or a code reading showing every such robot has a path back (and the operator is told it), or a fix that offers one, such as recon verifying the existing capture against its provenance and clearing a stale marker when every artifact matches.
