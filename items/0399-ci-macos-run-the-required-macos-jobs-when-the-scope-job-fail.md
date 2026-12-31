# #399 ci(macos): run the required macOS jobs when the scope job fails (a skipped required check lets a merge through untested, #398)

- Kind: pull, state: closed, by cody, created 2026-12-31T01:07:47-08:00
- Labels: merge-queue; milestone: none
- refs/pull/399/head -> main, merged: True

Closes #398.

Both macOS checks are required on `main`, and both wait for the `scope` job. When `scope` itself failed, they were skipped, and Forgejo counts a skipped required check as passed. Now they run unless `scope` finished and said no Mac is needed, so a Renovate update that touches nothing a Mac reads is still skipped.

Tried on a throwaway repo on this Forgejo (17.0.5) with a gate job that always fails: jobs with the old condition were skipped and the merge went through; jobs with the new one ran. This pull request itself only shows the ordinary case, where `scope` succeeds.

Same fix as SisyphusMD/whiskerless#326; the convention is SisyphusMD/project-rules#188.

The workflow test now requires the new condition. It cannot run the expression itself; the trial above is the proof of that.

A run that someone cancels by hand still leaves the two checks skipped, and so passed. That is unchanged.


## forgejo-actions, 2026-12-31T01:08:10-08:00

<!-- ai-review -->
**AI review** of `1e5d3e1d46`: Small, focused CI fix: the macOS jobs' `if` condition gains `!cancelled()` so a failed `scope` job no longer silently skips the required macOS checks. The test, changelog, and workflow change are all minimal and directly serve issue #398.

No findings.

Disagree? Reply on this PR with your reasoning; the reviewer re-reads every reply.
<!-- ai-review-state W10= -->
