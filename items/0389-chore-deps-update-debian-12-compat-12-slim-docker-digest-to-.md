# #389 chore(deps): update debian-12-compat:12-slim docker digest to 8fc2319

- Kind: pull, state: closed, by renovate, created 2026-12-18T19:07:52-08:00
- Labels: merge-queue; milestone: none
- refs/pull/389/head -> main, merged: True

This PR contains the following updates:

| Package | Update | Change |
|---|---|---|
| [debian-12-compat](https://hub.docker.com/_/debian) ([source](https://github.com/debuerreotype/docker-debian-artifacts)) | digest | `e67eeea` → `8fc2319` |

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
<!--renovate-debug:eyJjcmVhdGVkSW5WZXIiOiI0NS40MC4zIiwibGFiZWxzIjpbImRvY2tlciIsIm1lcmdlLXF1ZXVlIl0sInRhcmdldEJyYW5jaCI6Im1haW4iLCJ1cGRhdGVkSW5WZXIiOiI0NS40MC4zIn0=-->


## forgejo-actions, 2026-12-18T19:10:01-08:00

<!-- ai-review -->
**AI review** of `4b2e77c544`: Clean Renovate digest bump for the Debian 12 floor image across the two places it is pinned. The change is minimal, correctly scoped to the standing dependency-update issue, and the existing build and test jobs exercise the updated image.

No findings.

Disagree? Reply on this PR with your reasoning; the reviewer re-reads every reply.
<!-- ai-review-state W10= -->
