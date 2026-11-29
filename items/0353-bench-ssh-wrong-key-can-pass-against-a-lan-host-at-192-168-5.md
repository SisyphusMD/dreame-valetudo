# #353 Bench: ssh-wrong-key can pass against a LAN host at 192.168.5.1

- Kind: issue, state: open, by cody, created 2026-11-28T21:49:25-08:00
- Labels: status:blocked, type:bug; milestone: none

Found in the rc.54 X40 bench run (#346), 2026-11-28.

`ssh-wrong-key` passed while the bench host was on home Wi-Fi: a LAN device answers at 192.168.5.1 and refused the key, which the scenario counted as the robot rejecting it. Re-run on the robot AP gave a real pass.

Plan: before judging the key result, prove the host at 192.168.5.1 is the robot (the identity check install already does), and fail the scenario as "not on the robot AP" otherwise.

Parked 2026-11-28 at Cody's request ("Issues should be written and then parked"); picks up with the pre-release campaign, #346.
