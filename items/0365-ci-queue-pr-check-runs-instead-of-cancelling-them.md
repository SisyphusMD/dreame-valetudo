# #365 ci: queue PR check runs instead of cancelling them

- Kind: pull, state: closed, by cody, created 2026-12-07T13:48:34-08:00
- Labels: none; milestone: none
- chore/183-ci-queue-runs -> main, merged: False

Refs SisyphusMD/project-rules#183

Re-copy of the shared CI caller after SisyphusMD/project-rules#202: `cancel-in-progress: false` keeps PR check runs queued instead of cancelled, because Forgejo kept re-posting a cancelled run's "Has been cancelled" failure over the newer green run. Copies match requires it.

No tests: copies the shared CI caller; the shared gate's Copies match check proves the copy.


Re-run after SisyphusMD/project-rules#202 merged.

## forgejo-actions, 2026-12-07T13:56:48-08:00

<!-- ai-review -->
**AI review** of `0347943bc7`: Single-line CI config change (cancel-in-progress: true → false) re-copied from the shared workflow after project-rules#202, fixing the cancelled-run status-overwrite bug from #183. The diff is minimal, the issue link is present, and the 'No tests' justification (Copies match check validates the re-copy) is appropriate for a vendored workflow file.

No findings.

Disagree? Reply on this PR with your reasoning; the reviewer re-reads every reply.
<!-- ai-review-state W10= -->

## cody, 2026-12-07T17:07:16-08:00

Superseded by the revendor PR that merged today (it re-copies the same `ci.yml` and fixes the floor and ShellCheck failures that kept this one red). Closing.
