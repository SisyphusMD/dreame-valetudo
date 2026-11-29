# #352 Root gate: the config value changes between stock and rooted firmware, so re-root after a stock restore always safety-stops

- Kind: issue, state: open, by cody, created 2026-11-28T21:49:24-08:00
- Labels: status:blocked, type:bug; milestone: none

Found in the rc.54 X40 bench run (#346), 2026-11-28.

`fastboot getvar config` on the X40 returns a different value depending on the firmware on the robot, not on the loader payload:
- stock firmware: `d97c4de6f64818765e2faf9f14309818`
- rooted (July DustBuilder image): `d97c4de6f6481876621d11c8171dddb0`

Both loaders (July per-robot and Dustfab) report the stock value on a stock robot. So #345's premise (the tail changes per payload, recon re-records it) is wrong, and `root --force` after a stock restore always safety-stops: recon recorded the rooted value, the robot now reports the stock one. The check.txt token only covers `config[0:4]`, which is identical for both.

Worked around by hand on the bench: recon/config.txt switched to the live stock value, old value kept in config-history.txt.

Also seen: the Dustfab loader paired with the July image fails `oem prep` with "Wrong image, use the individual stage2 one"; the July per-robot loader succeeds.

Plan: decide which part of the config value identifies the robot (the first 16 hex look stable), compare only that in the root gate, and keep the full value as provenance. Fix or revert #345 accordingly.

Parked 2026-11-28 at Cody's request ("Issues should be written and then parked"); picks up with the pre-release campaign, #346.
