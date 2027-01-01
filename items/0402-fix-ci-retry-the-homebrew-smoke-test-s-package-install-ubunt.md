# #402 fix(ci): retry the Homebrew smoke test's package install (Ubuntu's server was mid-update and failed the job, #401)

- Kind: pull, state: closed, by cody, created 2026-12-31T16:00:31-08:00
- Labels: merge-queue; milestone: none
- refs/pull/402/head -> main, merged: True

Closes #401.

The Homebrew smoke test failed on December 16 because Ubuntu's server was in the middle of its own update. It ran apt once, with no second try.

It now refreshes the index and installs python3 together, up to five times over two and a half minutes, through `packaging/retry.sh`. Trying only the install again would read the same bad index. apt's own download retries are on, as in the other install tests, and a partly failed refresh counts as a failure. The image's added package sources (GitHub's and Launchpad's) are all removed, because nothing here uses them and an outage of one would now fail the job.

I built the step with a stand-in apt whose first install fails: it refreshed, installed and passed. A new test keeps the two commands together.


## forgejo-actions, 2026-12-31T16:02:08-08:00

<!-- ai-review -->
**AI review** of `d28743dd03`: Clean, focused fix for #401: the Homebrew smoke test's apt install is now retried together with its index refresh via the existing retry.sh, matching the pattern used by other packaging Dockerfiles. The structural test follows the existing convention in test_release_config.py, and the CHANGELOG entry is present.

No findings.

Disagree? Reply on this PR with your reasoning; the reviewer re-reads every reply.
<!-- ai-review-input c0cb0fbdd2903408dac79f851a685a1f7af3495e88b6165e4c204ade822f11c8 -->
<!-- ai-review-state W10= -->
