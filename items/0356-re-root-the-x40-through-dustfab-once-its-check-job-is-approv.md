# #356 Re-root the X40 through Dustfab once its check job is approved

- Kind: issue, state: open, by cody, created 2026-11-28T21:49:25-08:00
- Labels: status:blocked, type:chore; milestone: none

Dustfab does not know this X40's config value ("Unknown config value"). Cody uploaded the check data on 2026-11-28; it is in human review, no ETA, and expires 2026-12-29:
https://fab.valetudo.cloud/build/dreame/r2416/check/c9b988a3b5017fbbb/dc78bb5d48ea59eafa08c9570bb7901d9e58f637525bd6f1757bc1f495f3064e

Meanwhile the X40 runs the original July 2026 DustBuilder image, re-rooted off-book with its own loader, Valetudo 2026.10.0, settings matched to the other robots.

Plan: once the check is approved (re-check before 12-29), order the Dustfab build and re-root the X40 with the tool's normal path, as the release proof for the Dustfab root on this model.

Parked 2026-11-28: waits on Dustfab's human review.
