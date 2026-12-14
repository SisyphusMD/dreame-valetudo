# #372 ci: run the PR checks on gitea-mq merge branches (merge queue step 1)

- Kind: pull, state: closed, by cody, created 2026-12-09T09:12:20-08:00
- Labels: none; milestone: none
- refs/pull/372/head -> main, merged: True

Closes #371

Merge queue batch 2 (cody/agents#826), step 1: the required PR checks also run on pushes to `gitea-mq/**`, where the queue reads them as `(push)`. Publishing stays on its existing triggers. Each queue push gets its own concurrency group; PRs and tags keep one group per ref. Renovate's automerge becomes the `merge-queue` label. CONTRIBUTING and CHANGELOG are updated to match.

Jobs the queue's checks need (such as the CHANGELOG check) run on every event, and publish jobs stay gated on version tags, so a queue push never publishes. The proof run shows every queue context green.

Proof: this head is pushed to `gitea-mq/proof-371`, where mqcheck reads every queue context.

No tests: CI workflow and config only. The proof push is the test.


## forgejo-actions, 2026-12-09T09:14:38-08:00

<!-- ai-review -->
**AI review** of `289923cf81`: PR adds `gitea-mq/**` to CI push triggers, adjusts concurrency for merge-queue pushes, replaces Renovate automerge with `merge-queue` labels (with exclusions for held deps), and updates tests and docs accordingly. The changes are coherent, well-tested for the config portions, and the workflow trigger is validated by the proof push.

No findings.

Disagree? Reply on this PR with your reasoning; the reviewer re-reads every reply.
<!-- ai-review-state W10= -->
