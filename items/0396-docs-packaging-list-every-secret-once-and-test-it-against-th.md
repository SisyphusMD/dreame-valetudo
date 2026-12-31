# #396 docs(packaging): list every secret once and test it against the workflows (two were missing, #339)

- Kind: pull, state: closed, by cody, created 2026-12-30T06:26:31-08:00
- Labels: merge-queue; milestone: none
- refs/pull/396/head -> main, merged: True

Closes #339

`packaging/README.md` listed the repo's secrets twice, and neither list was complete.

- There is now one table. It gains `PROJECT_RULES_TOKEN`, `ISSUE_READ_TOKEN`, and the registry and signing keys that only the first list had. The two rows for the tap token are one.
- Each new row says where the secret is held. `ISSUE_READ_TOKEN` is not set and does not need to be, because this repo is public.
- The setup steps link to the table. Their own copy still said that the PyPI token was missing, though releases have been going to PyPI.

- The "Used by" column was out of date in five of ten rows. It now matches the workflows.

A new test compares the names and that column with the workflows, so the table can no longer drift.


## forgejo-actions, 2026-12-30T06:28:26-08:00

<!-- ai-review -->
**AI review** of `3483f96c04`: Docs-only fix for #339: consolidates the duplicate secrets table, adds the missing rows (PROJECT_RULES_TOKEN, ISSUE_READ_TOKEN, registry/signing keys), corrects the 'Used by' column, and adds a test that validates the table against the workflow files to prevent future drift. The change is focused, the test logic is sound, and no issues found.

No findings.

Disagree? Reply on this PR with your reasoning; the reviewer re-reads every reply.
<!-- ai-review-state W10= -->
