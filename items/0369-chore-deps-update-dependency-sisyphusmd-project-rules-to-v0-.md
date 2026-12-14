# #369 chore(deps): update dependency sisyphusmd/project-rules to v0.3.2 - autoclosed

- Kind: pull, state: closed, by renovate, created 2026-12-07T17:06:01-08:00
- Labels: none; milestone: none
- refs/pull/369/head -> main, merged: False

This PR contains the following updates:

| Package | Update | Change |
|---|---|---|
| [SisyphusMD/project-rules](https://forgejo.bryantserver.com/SisyphusMD/project-rules) | patch | `0.3.1` → `0.3.2` |

`refresh-pins.sh` re-vendors the standard at this tag on this branch, so the files and the lock should already agree with the pin. If the drift check still fails, the re-vendor did not run - check the task's output rather than re-vendoring by hand, because a manual fix here hides a broken automation.

---

### Release Notes

<details>
<summary>SisyphusMD/project-rules</summary>

### [`v0.3.2`](https://forgejo.bryantserver.com/SisyphusMD/project-rules/compare/v0.3.1...v0.3.2)

[Compare Source](https://forgejo.bryantserver.com/SisyphusMD/project-rules/compare/v0.3.1...v0.3.2)

</details>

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
<!--renovate-debug:eyJjcmVhdGVkSW5WZXIiOiI0NS4xOS4yIiwibGFiZWxzIjpbInBhdGNoLXVwZGF0ZSJdLCJ0YXJnZXRCcmFuY2giOiJtYWluIiwidXBkYXRlZEluVmVyIjoiNDUuMTkuMiJ9-->


## forgejo-actions, 2026-12-07T17:09:26-08:00

<!-- ai-review -->
**AI review** of `e8acd9e250`: Clean vendored standard update from project-rules v0.3.1 to v0.3.2: hash updates in STANDARD.lock, a new vendored release-qualification script, shellcheck version bump, and upstream's `printf|grep` → `grep <<<` / process-substitution refactors. All changes originate from the upstream tag and are verified by the existing `check-standard-sync.py` gate.

No findings.

Disagree? Reply on this PR with your reasoning; the reviewer re-reads every reply.
<!-- ai-review-state W10= -->
