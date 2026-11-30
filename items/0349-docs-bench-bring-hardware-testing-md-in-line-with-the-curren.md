# #349 docs(bench): bring HARDWARE-TESTING.md in line with the current bench runner

- Kind: pull, state: closed, by cody, created 2026-11-28T12:19:31-08:00
- Labels: none; milestone: none
- refs/pull/349/head -> main, merged: True

Refs #346 (the bench campaign audit; the campaigns themselves remain open there).

Corrects the stale items the audit found in docs/HARDWARE-TESTING.md against bench.py:

- campaign example uses the homebrew-rc channel and the current rc
- rekey scenarios: leave DREAME_SSHKEY unset so the conductor generates a key per scenario
- operator steps for fel-not-entered (answer YES to repeat recon), ctrl-c-recon, ssh-wrong-key (standalone DREAME_SSHKEY run) and rekey-wrong-serial (answer Yes to Try another serial?, approve the write)
- the failure table is one table again (two prose paragraphs moved below it)

ctrl-c-recon: when recon pulls the recovery backup, its first [y/N] question comes after the archive is published, so the old advice failed the scenario. The operator text in bench.py and the doc row now name the cue for each recon path: Ctrl-C while a `Pulling <name>.bin (n of N)` line is up when it pulls, the first [y/N] question when it skips the pull for firmware-write history, and always finish the retry, because an abandoned pull leaves root and stock restore refusing the capture. Both landing points come after recon binds the robot and records its config, so the retry really resumes recorded state (interrupting while it waits for FEL, as an earlier draft said, would not). Pinned by `test_ctrl_c_recon_guidance_names_the_interrupt_point_for_both_recon_paths`.

Checks: full Python suite (2513 passed), ruff, mypy. Codex and qx review findings addressed; two recon follow-ups they surfaced are #357 and #358.


## forgejo-actions, 2026-11-28T13:07:37-08:00

<!-- ai-review -->
**AI review** of `b8ce7c2b05`: Documentation refresh for HARDWARE-TESTING.md and bench.py operator text, with a new test pinning the ctrl-c-recon guidance. Both earlier findings are resolved: the correct Pulling-line cue replaces the wrong 'waits for FEL' text, and the test is now in the diff.

### Resolved

- **F1** (blocking, `src/dreame_valetudo/bench.py:181`) Stock-robot ctrl-c-recon cue tells operator to interrupt at the wrong point: 
  - Reviewer: The operator text now names the Pulling-line cue for the pull path and the first [y/N] question for the skip path. The test asserts 'waits for FEL' is absent from both bench.py guidance and the doc row.
- **F2** (blocking, `tests/python/test_bench.py:4253`) Test pinning the ctrl-c-recon guidance is not in the diff: 
  - Reviewer: The test test_ctrl_c_recon_guidance_names_the_interrupt_point_for_both_recon_paths is now in the diff, checking both bench.py operator text and the doc row, and pinning the source format strings.


Disagree? Reply on this PR with your reasoning; the reviewer re-reads every reply.
<!-- ai-review-state W3siaWQiOiAiRjEiLCAiZmlsZSI6ICJzcmMvZHJlYW1lX3ZhbGV0dWRvL2JlbmNoLnB5IiwgImxpbmUiOiAxODEsICJzZXZlcml0eSI6ICJibG9ja2luZyIsICJzdGF0dXMiOiAicmVzb2x2ZWQiLCAidGl0bGUiOiAiU3RvY2stcm9ib3QgY3RybC1jLXJlY29uIGN1ZSB0ZWxscyBvcGVyYXRvciB0byBpbnRlcnJ1cHQgYXQgdGhlIHdyb25nIHBvaW50IiwgImRldGFpbCI6ICIiLCAicmVzcG9uc2UiOiAiVGhlIG9wZXJhdG9yIHRleHQgbm93IG5hbWVzIHRoZSBQdWxsaW5nLWxpbmUgY3VlIGZvciB0aGUgcHVsbCBwYXRoIGFuZCB0aGUgZmlyc3QgW3kvTl0gcXVlc3Rpb24gZm9yIHRoZSBza2lwIHBhdGguIFRoZSB0ZXN0IGFzc2VydHMgJ3dhaXRzIGZvciBGRUwnIGlzIGFic2VudCBmcm9tIGJvdGggYmVuY2gucHkgZ3VpZGFuY2UgYW5kIHRoZSBkb2Mgcm93LiJ9LCB7ImlkIjogIkYyIiwgImZpbGUiOiAidGVzdHMvcHl0aG9uL3Rlc3RfYmVuY2gucHkiLCAibGluZSI6IDQyNTMsICJzZXZlcml0eSI6ICJibG9ja2luZyIsICJzdGF0dXMiOiAicmVzb2x2ZWQiLCAidGl0bGUiOiAiVGVzdCBwaW5uaW5nIHRoZSBjdHJsLWMtcmVjb24gZ3VpZGFuY2UgaXMgbm90IGluIHRoZSBkaWZmIiwgImRldGFpbCI6ICIiLCAicmVzcG9uc2UiOiAiVGhlIHRlc3QgdGVzdF9jdHJsX2NfcmVjb25fZ3VpZGFuY2VfbmFtZXNfdGhlX2ludGVycnVwdF9wb2ludF9mb3JfYm90aF9yZWNvbl9wYXRocyBpcyBub3cgaW4gdGhlIGRpZmYsIGNoZWNraW5nIGJvdGggYmVuY2gucHkgb3BlcmF0b3IgdGV4dCBhbmQgdGhlIGRvYyByb3csIGFuZCBwaW5uaW5nIHRoZSBzb3VyY2UgZm9ybWF0IHN0cmluZ3MuIn1d -->

## cody, 2026-11-28T16:18:09-08:00

Status 2026-11-28 ~16:10 PT: not merged; now mergeable=false after #347 merged (likely the CHANGELOG top entry). Next: update the branch, wait for CI, merge via /forgejo-merge (expected main tip 78611f1 plus the rc.54 prerelease commit), then delete the branch.
