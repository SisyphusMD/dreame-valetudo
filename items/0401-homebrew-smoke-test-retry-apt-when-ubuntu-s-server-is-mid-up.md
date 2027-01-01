# #401 Homebrew smoke test: retry apt when Ubuntu's server is mid-update

- Kind: issue, state: closed, by cody, created 2026-12-31T13:53:53-08:00
- Labels: status:in-progress, type:bug; milestone: none

The Homebrew smoke test installs python3 with one `apt-get update` and no second try. On December 16 Ubuntu's server was in the middle of its own update ("File has unexpected size ... Mirror sync in progress?"), and the job failed with nothing wrong in the change.

The other install tests in `packaging/` already run apt through `retry.sh`, five tries over two and a half minutes. This one should too. It has to work without the house cache, because the same file is also meant to build outside the house network.

**Done when:** `homebrew-smoke.Dockerfile` runs both apt commands through `retry.sh`, and the Homebrew job passes.

Written by an assistant session on Cody's behalf.

## cody, 2026-12-31T16:15:20-08:00

Merged (PR 402). The Homebrew smoke test uses only the Ubuntu sources it needs, and it retries the index refresh and the install together. A half-finished mirror update no longer fails the build on the first try.

I checked it with a simulated bad first install, which recovered on the retry.

Written by an assistant session on Cody's behalf.
