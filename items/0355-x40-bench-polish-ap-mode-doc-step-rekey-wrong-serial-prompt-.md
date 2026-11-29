# #355 X40 bench polish: AP-mode doc step, rekey-wrong-serial prompt wording, install key and AP wait

- Kind: issue, state: open, by cody, created 2026-11-28T21:49:25-08:00
- Labels: status:blocked, type:chore; milestone: none

Found in the rc.54 X40 bench run (#346), 2026-11-28.

1. Docs: the X40's AP comes up only after it has fully booted; then hold the two outer buttons (spot and dock) until it says "waiting for the network configuration". The current steps don't say the robot must be on first.
2. `rekey-wrong-serial`: the "Try another serial?" prompt expects **y** (the tool then fills the right serial); answering n fails the scenario. The wording reads the other way round.
3. After a re-root with an older per-robot image, install tried the workspace bench key, but that firmware only trusts the key it was built with; it took `DREAME_SSHKEY` to proceed. Install also probes 192.168.5.1 immediately, before the host has had a chance to join the AP.

Plan: fix the AP doc step, reword the prompt, and have install try the key recorded for the staged image (and wait for the AP) before failing.

Parked 2026-11-28 at Cody's request ("Issues should be written and then parked"); picks up with the pre-release campaign, #346.
