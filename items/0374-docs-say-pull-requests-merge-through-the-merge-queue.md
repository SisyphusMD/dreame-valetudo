# #374 docs: say pull requests merge through the merge queue

- Kind: pull, state: closed, by cody, created 2026-12-09T09:46:43-08:00
- Labels: merge-queue; milestone: none
- chore/mq-proof -> main, merged: True

Closes #373

One line in `CHANGELOG.md`. Branched one commit behind `main` on purpose: this PR is the proof that the queue tests a behind PR on `gitea-mq/<n>` and merges it.

No tests: documentation only.

## forgejo-actions, 2026-12-09T09:49:39-08:00

<!-- ai-review -->
**AI review** of `4317137d46`: Single-line CHANGELOG entry documenting the merge queue, closing #373. The diff is exactly one line in CHANGELOG.md; the 'No tests: documentation only' justification is accurate. The earlier finding F1 referenced files not present in this diff and is withdrawn.

### Withdrawn

- **F1** (suggestion, `.renovaterc.json:252`) PR description says "No tests: documentation only" but the PR changes CI config, Renovate config, and test files: The justification "documentation only" does not hold — the PR modifies `tests.yml`, `macos.yml`, `.renovaterc.json`, `refresh-pins.sh`, `test_release_config.py`, and `test_workflow_yaml.py`. The tests are in fact updated to cover the new behaviour, so no test coverage is missing, but the stated reason is inaccurate. Correct the description to something like "No new test files: existing config tests updated in-place" so the `No tests:` gate reason matches what the diff actually does.
  - Reviewer: Withdrawn. The diff for this PR contains exactly one added line in CHANGELOG.md and nothing else. None of the files cited (tests.yml, macos.yml, .renovaterc.json, refresh-pins.sh, test_release_config.py, test_workflow_yaml.py) appear in the diff. The 'No tests: documentation only' justification is accurate for a single CHANGELOG line.


Disagree? Reply on this PR with your reasoning; the reviewer re-reads every reply.
<!-- ai-review-state W3siaWQiOiAiRjEiLCAiZmlsZSI6ICIucmVub3ZhdGVyYy5qc29uIiwgImxpbmUiOiAyNTIsICJzZXZlcml0eSI6ICJzdWdnZXN0aW9uIiwgInN0YXR1cyI6ICJ3aXRoZHJhd24iLCAidGl0bGUiOiAiUFIgZGVzY3JpcHRpb24gc2F5cyBcIk5vIHRlc3RzOiBkb2N1bWVudGF0aW9uIG9ubHlcIiBidXQgdGhlIFBSIGNoYW5nZXMgQ0kgY29uZmlnLCBSZW5vdmF0ZSBjb25maWcsIGFuZCB0ZXN0IGZpbGVzIiwgImRldGFpbCI6ICJUaGUganVzdGlmaWNhdGlvbiBcImRvY3VtZW50YXRpb24gb25seVwiIGRvZXMgbm90IGhvbGQgXHUyMDE0IHRoZSBQUiBtb2RpZmllcyBgdGVzdHMueW1sYCwgYG1hY29zLnltbGAsIGAucmVub3ZhdGVyYy5qc29uYCwgYHJlZnJlc2gtcGlucy5zaGAsIGB0ZXN0X3JlbGVhc2VfY29uZmlnLnB5YCwgYW5kIGB0ZXN0X3dvcmtmbG93X3lhbWwucHlgLiBUaGUgdGVzdHMgYXJlIGluIGZhY3QgdXBkYXRlZCB0byBjb3ZlciB0aGUgbmV3IGJlaGF2aW91ciwgc28gbm8gdGVzdCBjb3ZlcmFnZSBpcyBtaXNzaW5nLCBidXQgdGhlIHN0YXRlZCByZWFzb24gaXMgaW5hY2N1cmF0ZS4gQ29ycmVjdCB0aGUgZGVzY3JpcHRpb24gdG8gc29tZXRoaW5nIGxpa2UgXCJObyBuZXcgdGVzdCBmaWxlczogZXhpc3RpbmcgY29uZmlnIHRlc3RzIHVwZGF0ZWQgaW4tcGxhY2VcIiBzbyB0aGUgYE5vIHRlc3RzOmAgZ2F0ZSByZWFzb24gbWF0Y2hlcyB3aGF0IHRoZSBkaWZmIGFjdHVhbGx5IGRvZXMuIiwgInJlc3BvbnNlIjogIldpdGhkcmF3bi4gVGhlIGRpZmYgZm9yIHRoaXMgUFIgY29udGFpbnMgZXhhY3RseSBvbmUgYWRkZWQgbGluZSBpbiBDSEFOR0VMT0cubWQgYW5kIG5vdGhpbmcgZWxzZS4gTm9uZSBvZiB0aGUgZmlsZXMgY2l0ZWQgKHRlc3RzLnltbCwgbWFjb3MueW1sLCAucmVub3ZhdGVyYy5qc29uLCByZWZyZXNoLXBpbnMuc2gsIHRlc3RfcmVsZWFzZV9jb25maWcucHksIHRlc3Rfd29ya2Zsb3dfeWFtbC5weSkgYXBwZWFyIGluIHRoZSBkaWZmLiBUaGUgJ05vIHRlc3RzOiBkb2N1bWVudGF0aW9uIG9ubHknIGp1c3RpZmljYXRpb24gaXMgYWNjdXJhdGUgZm9yIGEgc2luZ2xlIENIQU5HRUxPRyBsaW5lLiJ9XQ== -->
