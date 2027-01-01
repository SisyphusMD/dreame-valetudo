# #362 chore(deps): update quay.io/pypa/manylinux_2_28 docker tag to v2026.12.31-1

- Kind: pull, state: open, by renovate, created 2026-12-01T22:05:21-08:00
- Labels: none; milestone: none
- renovate/quay.io-pypa-manylinux_2_28-2026.x -> main, merged: False

This PR contains the following updates:

| Package | Update | Change |
|---|---|---|
| quay.io/pypa/manylinux_2_28 | minor | `2026.11.14-1` → `2026.12.31-1` |

Held for hand review: the glibc floor check runs in CI, but no check encodes judgement about the toolchain change itself.

---

### Configuration

📅 **Schedule**: (UTC)

- Branch creation
  - At any time (no schedule defined)
- Automerge
  - At any time (no schedule defined)

🚦 **Automerge**: Disabled by config. Please merge this manually once you are satisfied.

♻ **Rebasing**: Whenever PR becomes conflicted, or you tick the rebase/retry checkbox.

🔕 **Ignore**: Close this PR and you won't be reminded about this update again.

---

 - [ ] <!-- rebase-check -->If you want to rebase/retry this PR, check this box

---

Refs #294: standing issue for dependency updates.

No tests: dependency pins and their generated files are checked by the existing build and test jobs.
<!--renovate-debug:eyJjcmVhdGVkSW5WZXIiOiI0NS4xMS4yIiwibGFiZWxzIjpbImRvY2tlciIsIm1pbm9yLXVwZGF0ZSJdLCJ0YXJnZXRCcmFuY2giOiJtYWluIiwidXBkYXRlZEluVmVyIjoiNDUuNjAuNSJ9-->


## forgejo-actions, 2026-12-01T22:12:04-08:00

<!-- ai-review -->
**AI review** of `6e20393ff4` (read at `6e20393ff4`; nothing it reads has changed since): Clean Renovate minor bump of the manylinux_2_28 Docker image tag and digest in packaging/release-pins.env. Single-line change, correctly references the standing issue #294, preserves the existing format and renovate annotation, and is appropriately held for hand review. No issues found.

No findings.

Disagree? Reply on this PR with your reasoning; the reviewer re-reads every reply.
<!-- ai-review-input 7c1af134f5fb8fc8dcb5bd5d44bd14cc2ea071504a325a94c615736a36970844 -->
<!-- ai-review-state W10= -->
