# #349 docs(bench): bring HARDWARE-TESTING.md in line with the current bench runner

- Kind: pull, state: open, by cody, created 2026-11-28T12:19:31-08:00
- Labels: none; milestone: none
- docs/346-bench-plan-refresh -> main, merged: False

Part of #346 (the bench campaign audit).

Corrects the stale items the audit found in docs/HARDWARE-TESTING.md against bench.py:

- campaign example uses the homebrew-rc channel and the current rc
- rekey scenarios: leave DREAME_SSHKEY unset so the conductor generates a key per scenario
- operator steps for fel-not-entered (answer YES to repeat recon), ctrl-c-recon, ssh-wrong-key (standalone DREAME_SSHKEY run) and rekey-wrong-serial (answer Yes to Try another serial?, approve the write)
- the failure table is one table again (two prose paragraphs moved below it)

ctrl-c-recon: on a stock robot the first [y/N] question comes after the recovery archive is published, so the old advice failed the scenario; the runner's operator text in bench.py says the same now.

Checks: test_bench.py (437 passed), ruff. Codex review findings addressed.


## forgejo-actions, 2026-11-28T13:07:37-08:00

<!-- ai-review -->
**AI review** of `1b6a752eaf`: Documentation corrections to HARDWARE-TESTING.md aligning operator instructions with the current bench runner, plus a matching operator-text string update in bench.py and a CHANGELOG entry. The diff is small, focused on one concern, and the code change is a string literal only — no new behaviour requiring tests.

No findings.

Disagree? Reply on this PR with your reasoning; the reviewer re-reads every reply.
<!-- ai-review-state W10= -->

## cody, 2026-11-28T16:18:09-08:00

Status 2026-11-28 ~16:10 PT: not merged; now mergeable=false after #347 merged (likely the CHANGELOG top entry). Next: update the branch, wait for CI, merge via /forgejo-merge (expected main tip 78611f1 plus the rc.54 prerelease commit), then delete the branch.
