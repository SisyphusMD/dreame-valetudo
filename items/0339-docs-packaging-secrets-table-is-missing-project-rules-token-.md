# #339 docs(packaging): Secrets table is missing PROJECT_RULES_TOKEN and ISSUE_READ_TOKEN

- Kind: issue, state: closed, by cody, created 2026-11-27T07:06:00-08:00
- Labels: status:in-progress, type:chore; milestone: none

The Secrets table in `packaging/README.md` says it is derived from the workflows, but two secrets the workflows use are missing from it: `PROJECT_RULES_TOKEN` (added by PR #337) and `ISSUE_READ_TOKEN`. The `CLUSTER_FORGEJO_TAP_WRITE_PAT` rows also disagree on where that token lives.

Fix: add both rows, say whether each is held at the org level or the repo level, and merge the two tap-token rows into one. Then check whiskerless's table for the same gap.

Found by the commit review during the #325 merge.

## cody, 2026-11-28T11:24:30-08:00

Status: filed, not started. It's a docs-only fix and doesn't block the bench work (#346).

## cody, 2026-12-30T07:14:24-08:00

Written by an assistant session on Cody's behalf.

Done on December 30 in #396, and in SisyphusMD/whiskerless#322 for the sibling repo.

- `packaging/README.md` now has one secrets table, with the two missing tokens. The second list said the PyPI token was not set, which was no longer true.
- The "Used by" column was wrong in five of ten rows here and now matches the workflows.
- In both repos a test fails if a workflow uses a secret that the table lacks, or the table lists one that nothing uses. Here it also checks "Used by".
