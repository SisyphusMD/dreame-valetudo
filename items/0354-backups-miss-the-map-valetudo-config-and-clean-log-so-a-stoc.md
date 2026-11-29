# #354 Backups miss the map, Valetudo config and clean log, so a stock restore loses them

- Kind: issue, state: open, by cody, created 2026-11-28T21:49:25-08:00
- Labels: status:blocked, type:bug; milestone: none

Found in the rc.54 X40 bench run (#346), 2026-11-28.

The tool's backups hold only `/mnt/private/ULI/factory` and `/mnt/misc`. A stock restore plus factory reset then loses, with no copy anywhere:
- the map (`/data/map`, `/data/DivideMap`)
- the Valetudo config (`/data/valetudo_config.json`: MQTT identity, settings)
- the clean log (`/data/config/ava/clean_log.db`), from which the firmware recomputes lifetime totals at boot, so editing `clean_log.json` does not stick

On the X40 this cost the map and the lifetime totals (53 cleanups, 2833 min, 377 m²). Consumables survived in `/mnt/misc/consumable.json` and were restored from backup.

Plan: add those `/data` paths to the pre-restore backup, and offer to put them back after re-root (map, Valetudo config and clean log together, since they reference each other).

Parked 2026-11-28 at Cody's request ("Issues should be written and then parked"); picks up with the pre-release campaign, #346.
