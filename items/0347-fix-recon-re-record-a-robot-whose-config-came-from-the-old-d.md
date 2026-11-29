# #347 fix(recon): re-record a robot whose config came from the old dustbuilder payload

- Kind: pull, state: closed, by cody, created 2026-11-28T11:43:02-08:00
- Labels: none; milestone: none
- fix/345-payload-config-migration -> main, merged: True

Closes #345

Under the old dustbuilder payload the config value was stable across sessions (the D10S read the same full value on Jul 31 and in three Aug 19 sessions). Dustfab's payload reports the same first bytes and a different tail, so recon refused every robot recorded before the payload change.

- Recon accepts a stored value with the same 8-hex prefix as the same robot recorded under another payload, re-records it, and keeps the old value in `recon/config-history.txt`.
- The sha256 of the payload that reported each value is recorded in `recon/config-payload.txt`; a differing tail under the same recorded payload still stops as a different robot.
- Re-recording clears the completed-recon and staged-image markers, so an interrupted refresh cannot authorize a flash and the image is rebuilt from the new value. The recovery backup state is carried over.
- Adoption of an unselected robot uses the prefix (more than one match stops); an explicitly selected robot resolves that ambiguity, and a different dir that already holds the exact value stops as a stale duplicate.
- Root's flash gate keeps full 32-hex equality. The research notes that said the tail drifts per session are corrected.

Checks: ruff, mypy, full pytest (2512 passed). Codex review findings addressed (payload evidence, marker invalidation, explicit selection, stale image).


## forgejo-actions, 2026-11-28T12:34:40-08:00

<!-- ai-review -->
**AI review** of `c8741852ea`: Well-implemented fix for the payload-dependent config tail: prefix-based adoption with payload-sha evidence, marker invalidation on re-record, stale-duplicate detection, and full 32-hex equality preserved on the destructive root gate. Tests cover all new branches (adoption, re-record, ambiguity stop, same-payload stop, stale duplicate, marker clearing, explicit selection). No blocking issues found.

No findings.

Disagree? Reply on this PR with your reasoning; the reviewer re-reads every reply.
<!-- ai-review-state W10= -->
