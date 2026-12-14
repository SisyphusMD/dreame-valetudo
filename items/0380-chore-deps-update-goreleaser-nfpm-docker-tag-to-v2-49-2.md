# #380 chore(deps): update goreleaser/nfpm docker tag to v2.49.2

- Kind: pull, state: closed, by renovate, created 2026-12-11T20:05:30-08:00
- Labels: merge-queue; milestone: none
- refs/pull/380/head -> main, merged: True

This PR contains the following updates:

| Package | Update | Change |
|---|---|---|
| [goreleaser/nfpm](https://github.com/goreleaser/nfpm) | patch | `v2.49.1` → `v2.49.2` |

---

### Release Notes

<details>
<summary>goreleaser/nfpm</summary>

### [`v2.49.2`](https://github.com/goreleaser/nfpm/releases/tag/v2.49.2)

[Compare Source](https://github.com/goreleaser/nfpm/compare/v2.49.1...v2.49.2)

#### Changelog

##### Bug fixes

- [`5614537`](https://github.com/goreleaser/nfpm/commit/5614537372de80eba1476714a92af5cbb3ff5c46): fix(deb): replace github.com/blakesmith/ar with github.com/anchore/ar ([#&#8203;1232](https://github.com/goreleaser/nfpm/issues/1232)) ([@&#8203;caarlos0](https://github.com/caarlos0))

**Full Changelog**: <https://github.com/goreleaser/nfpm/compare/v2.49.1...v2.49.2>

#### Helping out

This release is only possible thanks to **all** the support of **awesome people**!

Want to be one of them?
You can [sponsor](https://goreleaser.com/sponsors/) or [contribute with code](https://goreleaser.com/contributing).

#### Where to go next?

- nFPM is a satellite project from GoReleaser. [Check it out](https://goreleaser.com)!
- Find examples and commented usage of all options in our [website](https://nfpm.goreleaser.com/).
- Reach out on [Discord](https://discord.gg/RGEBtg8vQ6) and [Twitter](https://twitter.com/goreleaser)!

<a href="https://goreleaser.com"><img src="https://raw.githubusercontent.com/goreleaser/artwork/master/opencollective-header.png" with="100%" alt="GoReleaser logo"></a>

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
<!--renovate-debug:eyJjcmVhdGVkSW5WZXIiOiI0NS4zMC4yIiwibGFiZWxzIjpbImRvY2tlciIsIm1lcmdlLXF1ZXVlIiwicGF0Y2gtdXBkYXRlIl0sInRhcmdldEJyYW5jaCI6Im1haW4iLCJ1cGRhdGVkSW5WZXIiOiI0NS4zMC4yIn0=-->


## forgejo-actions, 2026-12-11T20:07:35-08:00

<!-- ai-review -->
**AI review** of `ac2ae4f08d`: Clean Renovate patch bump of the nfpm Docker image (v2.49.1 → v2.49.2) in the release pins file. Single-line change, correct digest update, references the standing dependency-update issue, and the existing package-build CI exercises the image. No issues found.

No findings.

Disagree? Reply on this PR with your reasoning; the reviewer re-reads every reply.
<!-- ai-review-state W10= -->
