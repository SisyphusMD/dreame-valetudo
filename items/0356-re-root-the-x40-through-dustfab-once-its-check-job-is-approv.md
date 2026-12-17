# #356 Re-root the X40 through Dustfab once its check job is approved

- Kind: issue, state: open, by cody, created 2026-11-28T21:49:25-08:00
- Labels: status:blocked, type:chore; milestone: none

Dustfab does not know this X40's config value ("Unknown config value"). Cody uploaded the check data on 2026-11-28; it is in human review, no ETA, and expires 2026-12-29:
https://fab.valetudo.cloud/build/dreame/r2416/check/c9b988a3b5017fbbb/dc78bb5d48ea59eafa08c9570bb7901d9e58f637525bd6f1757bc1f495f3064e

Meanwhile the X40 runs the original July 2026 DustBuilder image, re-rooted off-book with its own loader, Valetudo 2026.10.0, settings matched to the other robots.

Plan: once the check is approved (re-check before 12-29), order the Dustfab build and re-root the X40 with the tool's normal path, as the release proof for the Dustfab root on this model.

Parked 2026-11-28: waits on Dustfab's human review.

## cody, 2026-12-15T13:46:21-08:00

Retry on 2026-12-15, 1:46 PM PT (approved by Cody, who completed the site's human check): Dustfab still answers "Unknown config value".

- Form: X40 Ultra (r2416), firmware 1782, FEL package, the stock config value from recon, the recorded serial, the robot's current SSH key. No build was queued.
- The check job page still shows "review", with no decision. It expires 2026-12-28, 8:45 PM PT.

Next: retry around 2026-12-26, before the page expires. The site says a polite ping to the reviewer is fine "after a while"; that needs Cody's go-ahead. The vacuum was not touched.
