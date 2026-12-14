# #368 fix(ci): install the Python floor with uv and fix ShellCheck 0.12.0 findings

- Kind: pull, state: closed, by cody, created 2026-12-07T15:26:16-08:00
- Labels: none; milestone: none
- refs/pull/368/head -> main, merged: True

Closes #366

- The Python 3.11.0 floor jobs ran setup-python, which has no 3.11.0 build for Ubuntu 26.04, and uv's managed builds carry only the newest 3.11 patch. They now run in the official `python:3.11.0` image, pinned by digest, through `packaging/run-in-floor.sh`, which asserts the interpreter is exactly 3.11.0. The Renovate rule that keeps the floor from moving now targets that image pin.
- This repo's own scripts no longer pipe into `grep -q` (SC2337), so the macOS ShellCheck passes. The vendored shared scripts get the same fix from SisyphusMD/project-rules#203 after a standard release; until then their copies still fail on the newest ShellCheck.
- `ci.yml` is re-copied from the standard (the content of the open re-copy PR #365), which should clear Copies match.


## forgejo-actions, 2026-12-07T15:31:47-08:00

<!-- ai-review -->
**AI review** of `063c2d3edf`: The PR correctly addresses all three causes of CI red from issue #366: the Python 3.11.0 floor job now runs in the pinned official image via a new helper script, SC2337 pipe-into-grep-q patterns are replaced with process substitution or here-strings throughout the repo's own scripts, and ci.yml is re-copied from the standard. The standard update to v0.3.2 brings the upstream SC2337 fixes for the vendored shared scripts. Tests are updated to match the new floor-job structure and the heredoc exemption in the workflow-security test.

No findings.

Disagree? Reply on this PR with your reasoning; the reviewer re-reads every reply.
<!-- ai-review-state W10= -->
