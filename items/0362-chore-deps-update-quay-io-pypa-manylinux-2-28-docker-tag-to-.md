# #362 chore(deps): update quay.io/pypa/manylinux_2_28 docker tag to v2026.12.03-1

- Kind: pull, state: open, by renovate, created 2026-12-01T22:05:21-08:00
- Labels: none; milestone: none
- renovate/quay.io-pypa-manylinux_2_28-2026.x -> main, merged: False

This PR contains the following updates:

| Package | Update | Change |
|---|---|---|
| quay.io/pypa/manylinux_2_28 | minor | `2026.11.14-1` → `2026.12.03-1` |

Held for hand review: the glibc floor check runs in CI, but no check encodes judgement about the toolchain change itself.

---

### Configuration

📅 **Schedule**: (UTC)

- Branch creation
  - At any time (no schedule defined)
- Automerge
  - At any time (no schedule defined)

🚦 **Automerge**: Disabled by config. Please merge this manually once you are satisfied.

♻ **Rebasing**: Whenever PR is behind base branch, or you tick the rebase/retry checkbox.

🔕 **Ignore**: Close this PR and you won't be reminded about this update again.

---

 - [ ] <!-- rebase-check -->If you want to rebase/retry this PR, check this box

---

Refs #294: standing issue for dependency updates.

No tests: dependency pins and their generated files are checked by the existing build and test jobs.
<!--renovate-debug:eyJjcmVhdGVkSW5WZXIiOiI0NS4xMS4yIiwidXBkYXRlZEluVmVyIjoiNDUuMTQuMSIsInRhcmdldEJyYW5jaCI6Im1haW4iLCJsYWJlbHMiOlsiZG9ja2VyIiwibWlub3ItdXBkYXRlIl19-->


## forgejo-actions, 2026-12-01T22:12:04-08:00

<!-- ai-review -->
**AI review** of `567aa5b408`: Renovate-only bump of the pinned manylinux image tag and digest, tied to the standing dependency-update issue. The diff is minimal, the no-tests reason is satisfied by the existing build/test jobs, and no correctness, security, or rule violations are apparent.

No findings.

Disagree? Reply on this PR with your reasoning; the reviewer re-reads every reply.
<!-- ai-review-state W10= -->
