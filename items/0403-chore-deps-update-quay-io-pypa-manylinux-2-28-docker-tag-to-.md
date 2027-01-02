# #403 chore(deps): update quay.io/pypa/manylinux_2_28 docker tag to v2027

- Kind: pull, state: open, by renovate, created 2027-01-01T09:04:52-08:00
- Labels: none; milestone: none
- renovate/quay.io-pypa-manylinux_2_28-2027.x -> main, merged: False

This PR contains the following updates:

| Package | Update | Change |
|---|---|---|
| quay.io/pypa/manylinux_2_28 | major | `2026.11.14-1` → `2027.01.01-2` |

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
<!--renovate-debug:eyJjcmVhdGVkSW5WZXIiOiI0NS42MS4wIiwibGFiZWxzIjpbImRvY2tlciIsIm1ham9yLXVwZGF0ZSJdLCJ0YXJnZXRCcmFuY2giOiJtYWluIiwidXBkYXRlZEluVmVyIjoiNDUuNjEuMCJ9-->


## forgejo-actions, 2027-01-01T09:05:06-08:00

<!-- ai-review -->
**AI review** of `35744b9d49` (read at `35744b9d49`; nothing it reads has changed since): Single-line Renovate bump of the manylinux_2_28 Docker image tag and digest in packaging/release-pins.env, referencing the standing dependency-update issue #294. The diff is minimal, correctly scoped, and the existing CI build jobs exercise the new toolchain.

No findings.

Disagree? Reply on this PR with your reasoning; the reviewer re-reads every reply.
<!-- ai-review-input 363fbb35dbeadc1a0d31544cab57acd7755b178ee558470ce0d33fac524166f4 -->
<!-- ai-review-state W10= -->
