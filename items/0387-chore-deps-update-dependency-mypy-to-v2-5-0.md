# #387 chore(deps): update dependency mypy to v2.5.0

- Kind: pull, state: open, by renovate, created 2026-12-16T08:08:05-08:00
- Labels: merge-queue, mq/waiting; milestone: none
- renovate/mypy-2.x -> main, merged: False

This PR contains the following updates:

| Package | Change | [Age](https://docs.renovatebot.com/merge-confidence/) | [Confidence](https://docs.renovatebot.com/merge-confidence/) |
|---|---|---|---|
| [mypy](https://github.com/python/mypy) ([changelog](https://mypy.readthedocs.io/en/latest/changelog.html)) | `2.4.1` → `2.5.0` | ![age](https://developer.mend.io/api/mc/badges/age/pypi/mypy/2.5.0?slim=true) | ![confidence](https://developer.mend.io/api/mc/badges/confidence/pypi/mypy/2.4.1/2.5.0?slim=true) |
| [mypy](https://github.com/python/mypy) ([changelog](https://mypy.readthedocs.io/en/latest/changelog.html)) | `==2.4.1` → `==2.5.0` | ![age](https://developer.mend.io/api/mc/badges/age/pypi/mypy/2.5.0?slim=true) | ![confidence](https://developer.mend.io/api/mc/badges/confidence/pypi/mypy/2.4.1/2.5.0?slim=true) |

`test_pinned_toolchain_matches_the_lockfile` fails unless pyproject.toml, `uv.lock`, and the workflow literals all name the same version. If this PR is red because Renovate could not relock, run `uv lock` and commit `uv.lock` here.

---

### Release Notes

<details>
<summary>python/mypy (mypy)</summary>

### [`v2.5.0`](https://github.com/python/mypy/compare/v2.4.1...v2.5.0)

[Compare Source](https://github.com/python/mypy/compare/v2.4.1...v2.5.0)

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

🔕 **Ignore**: Close this PR and you won't be reminded about these updates again.

---

 - [ ] <!-- rebase-check -->If you want to rebase/retry this PR, check this box

---

Refs #294: standing issue for dependency updates.

No tests: dependency pins and their generated files are checked by the existing build and test jobs.
<!--renovate-debug:eyJjcmVhdGVkSW5WZXIiOiI0NS4zOS4wIiwibGFiZWxzIjpbIm1lcmdlLXF1ZXVlIiwibWlub3ItdXBkYXRlIl0sInRhcmdldEJyYW5jaCI6Im1haW4iLCJ1cGRhdGVkSW5WZXIiOiI0NS4zOS4wIn0=-->


## forgejo-actions, 2026-12-16T08:09:16-08:00

<!-- ai-review -->
**AI review** of `90a364bfcf`: Renovate minor bump of mypy 2.4.1 → 2.5.0, applied consistently to the four workflow toolchain literals, the pinned dev group in pyproject.toml, and a regenerated uv.lock (mypy plus its transitive deps librt and mypy-extensions). The change is exactly what the standing dependency-updates issue #294 covers, the lockfile churn is generated and necessary for the pinned-toolchain test to stay green, and the `No tests:` reason holds because the existing pin-consistency test and CI type-check job exercise the bump.

No findings.

Disagree? Reply on this PR with your reasoning; the reviewer re-reads every reply.
<!-- ai-review-state W10= -->
