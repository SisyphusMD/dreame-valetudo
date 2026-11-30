# #346 bench: audit the test plans and run the full pre-release campaign on all three robots

- Kind: issue, state: open, by cody, created 2026-11-28T11:24:18-08:00
- Labels: status:blocked, type:chore; milestone: none

Cody, 2026-11-28: "we need to finish all bench work today. And I have three robots we can do it on. And all the full testing we do before a release. So please audit our testing plans and lmk when you need help. I remember we had built a whole bench routine that I never got back to a few months ago"

Plan:
1. Audit the testing plans against the current code: `docs/HARDWARE-TESTING.md`, the `dreame-valetudo bench` runner (`bench list`, `bench plan`, `bench campaign`), the untracked `.claude/BENCH-RC15-FINDINGS.md`, and the rc.16-era bench handoff memory. Find what is stale since the Dustfab port (rc.50) and the FEL change (rc.53).
2. Fix the config-value identity problem (#345) first, because it blocks recon, rekey, restore and the root cross-check on every robot recorded before Dustfab.
3. Cut a fresh rc, then run a full bench campaign on each of the three robots from the MacBook Air: Downstairs Vacuum (X40 Ultra r2416), the D10S Plus bench robot (r2240), and the third robot (to be confirmed with Cody).
4. Cut the stable 0.3.0 once the campaigns pass.

Bench facts: the MacBook Air is reachable from the workbench over a reverse SSH tunnel (`ssh -p 22022 cody@localhost`). Runs go in a tmux session there (`/opt/homebrew/bin/tmux`, session `dvbench`), and the physical steps go to Cody. On the X40 Ultra the breakout PCB plugs in directly, printed side toward the lidar tower.

Depends on #345.

## cody, 2026-11-28T12:00:20-08:00

Third robot (Cody, 2026-11-28: "whichever model is the upstairs vacuum on ha"): Upstairs Vacuum, a Dreame D10S Plus running Valetudo 2025.08.0 (HA device in upstairs_hallway). It has no workspace on the MacBook Air yet, so its campaign starts from adoption of an already-rooted robot. As a second D10S Plus it also makes the wrong-robot and multi-robot-selection scenarios runnable against the D10S bench robot.

## cody, 2026-11-28T12:14:21-08:00

Robot fleet, checked 2026-11-28 against Home Assistant and the Air workspaces (Cody: four robots; the bench one has a broken wheel and takes the riskier tests):

- Downstairs Vacuum: X40 Ultra (r2416), workspace Downstairs-Vacuum, rooted.
- Bench robot: D10S Plus (r2240), workspace D10S-Plus-Bench, rooted; HA shows it as Downstairs Old Vacuum (Valetudo 2026.05.0). Broken wheel, so it takes the destructive and risky scenarios.
- Upstairs Vacuum: a second D10S Plus (Valetudo 2025.08.0), no workspace yet. Third campaign robot.
- Primary Bedroom Vacuum: Z10 Pro (p2028). A UART model: 0.3.0 only prints the manual procedure, and its automation and hardware qualification are the 0.4 plan (docs/UART-0.4.md), so it is outside this campaign.

## cody, 2026-11-28T12:20:32-08:00

`bench plan` on rc.53, 2026-11-28 (read-only; probe campaign dirs removed afterwards):

- X40 Ultra (Downstairs-Vacuum): stock-restore, decline-restore and terminal-loss-restore are READY (its pre-root capture qualifies), so the full stock-restore then reroot-after-restore cycle is possible on it.
- D10S Plus bench robot: the whole restore family is WAIT, because its recovery capture was never attested as untouched factory firmware and it has no prebuilt kit.
- Both: the FEL scenarios, wrong-model-root, rooted-resume, diagnose, valetudo-update, post-root-install, implementation-fix and the Wi-Fi interruption scenarios are READY. stock-recon, first-root, decline-flash, terminal-loss-root and usb-drop-recon are WAIT on both (already rooted).

Release acceptance item 3 asks a flash-changing rc (the FEL change, #325, is one) to complete the stock-to-Valetudo sequence on the X40. Only the X40 can do that. Open question for Cody.

## cody, 2026-11-28T12:25:08-08:00

Decision (Cody, 2026-11-28, "Yes"): run stock-restore then reroot-after-restore on the X40 Ultra (Downstairs Vacuum) in the rc campaign, to satisfy release acceptance item 3.

## cody, 2026-11-28T16:18:08-08:00

Status 2026-11-28 ~16:10 PT (session rotating):

- #345 fixed by PR #347 (merged, 78611f1). rc.54 cut from it (tag v0.3.0-rc.54 at 70a3da4), tap PRs SisyphusMD/homebrew-tap #42 (formula) and #43 (bottles) merged and verified. The MacBook Air runs dreame-valetudo 0.3.0-rc.54 from the brew rc formula.
- X40 campaign `0.3.0-rc.54-x40-brew` is running in tmux `dvbench` on the Air (env: DREAME_BENCH_BUILD=0.3.0-rc.54, DREAME_BENCH_CHANNEL=homebrew-rc, DREAME_MODEL=x40-ultra, DREAME_ROBOT=Downstairs-Vacuum, DREAME_SSHKEY unset). host-smoke passed; paused at 4/43 already-rooted-root waiting for Cody's Enter and typed arming phrase.
- The X40 has no recovery provenance (its July 14 capture predates it), so already-rooted-recon and rekey-over-usb are WAIT until stock-restore seals it: restore asks Cody to type the robot name and attest the capture was untouched stock. Cody approved the stock-restore then reroot-after-restore cycle on the X40.
- Hardware proof for #345: the first completed recon on the X40 (e.g. fel-wrong-timing) should print the re-recorded-config notice and write recon/config-history.txt.
- Open PR #349 (bench doc refresh) is now mergeable=false, most likely a CHANGELOG conflict with #347's entry; update the branch, rerun CI, merge. Then delete branches fix/345-payload-config-migration and docs/346-bench-plan-refresh after verifying both merges.
- Next: X40 campaign, then the D10S bench robot (risky scenarios; restore family WAIT), then the Upstairs D10S Plus (no workspace yet, starts at adoption). Z10 Pro is out of scope (UART, 0.4). Then stable 0.3.0.
- Capacity note: workerbig is cordoned, so the big runner pool is down and CI queues for 20-50 minutes.


## cody, 2026-11-28T17:57:26-08:00

Status 2026-11-28 ~18:00 PT (bench pod restarting; picking up right after):

- X40 campaign `0.3.0-rc.54-x40-brew` moved to the Mac Studio at Cody's request (rule change: cody/agents#424). Workspace copied from the Air (X40 only) to Studio `~/dreame-valetudo`, Studio brew `dreame-valetudo-rc` upgraded rc.53 -> rc.54, bench key `~/.ssh/dreame-bench-e*` copied. Running in Studio tmux `dvbench`; Studio is on the X40's AP over Wi-Fi (en1 192.168.5.100) and on the LAN over Ethernet. The Air's copy of the campaign is still paused at offline-cached-binary and is now stale; the Studio copy is the live one.
- The X40 had been powered off since ~11:09 PT, which is why its AP never came up. Powered on, the two outer buttons do start its AP.
- Results so far (Studio report): passed host-smoke, already-rooted-root, rekey-dry-run, rekey-over-ssh. Failed: post-root-install, implementation-fix, rooted-resume, valetudo-update (SSH auth with `dreame-bench-e` refused: the X40, a legacy-unknown root from July, only authorized `cody@mba`), and diagnose, wifi-drop-backup, ctrl-c-push as follow-on failures. rekey-wrong-serial: the tool refused the altered serial correctly, then answering `n` at "Try another serial?" was recorded as "cancelled unexpectedly" (check whether that prompt should be answered automatically or the answer counted as the expected end).
- rekey-over-ssh replaced the X40's only key `cody@mba` with the bench key; the Air's key must be re-added at the end.
- Paused at 14/43 fel-not-entered, which needs the X40 opened with the breakout PCB and USB to the Studio.
- Next: rerun the SSH-failed scenarios now that the bench key is authorized; then the FEL family when Cody has the X40 open; PR #349 needs its body to name its issue (Issue link gate) and the Tests-with-code/shared-gate failures read.
- Studio temporary items to remove at the end: `~/dreame-valetudo`, `~/.ssh/dreame-bench-e*`, `~/dv-keytest`, tmux `dvbench`, Wi-Fi back to CasaBryant; decide whether the rc.54 brew upgrade stays.


## cody, 2026-11-28T21:49:40-08:00

Status 2026-11-28 (evening), X40 on the Mac Studio, rc.54 from the Homebrew rc tap:

- Campaign scenarios run and recorded under `0.3.0-rc.54-x40-brew`. Honest fails, to re-run: `terminal-loss-restore` (the write finished before the terminal could be closed) and `offline-cached-binary` (the Studio stayed online over Ethernet; needs a truly offline laptop).
- Stock restore and factory reset worked. Dustfab then rejected the X40's config value; the check job is in human review: #356.
- To get the X40 back, it was re-rooted off-book with the original July DustBuilder image (own per-robot loader). The recorded config had to be switched by hand to the stock value first: #352. Valetudo 2026.10.0 installed; MQTT identity, NTP, login and settings matched to the other robots; consumables restored. The map and lifetime totals were lost: #354.
- Other findings: #353 (ssh-wrong-key false pass), #355 (AP doc step, rekey prompt wording, install key).
- All three robots now use the house NTP server (192.168.10.5; they had the DNS server .10.3), and the two D10S Pluses are being stepped up to Valetudo 2026.10.0.

Next, when Cody resumes: PR #349 (bench doc refresh) needs its CI fixed and merging, then the branches `fix/345-payload-config-migration` and `docs/346-bench-plan-refresh` deleted; the two re-runs above; the D10S bench robot and Upstairs D10S campaigns; then stable 0.3.0.

Parked at Cody's request. The Studio keeps the workspace (`~/dreame-valetudo`, including tonight's backups) so the campaign can resume there.

## cody, 2026-11-29T18:30:53-08:00

Status 2026-11-29 ~18:25 PT, PR #349 (bench doc refresh): ready to merge at head b8ce7c2, all 19 CI statuses green, and the AI review has no open findings. The body now says Refs #346, because the campaigns stay open here. The ctrl-c-recon operator text in bench.py and the doc row now name the interrupt point for each recon path: during the 'Pulling <name>.bin (n of N)' line when recon pulls the recovery backup, and at the first [y/N] question when it skips the pull for firmware-write history. They also warn that an abandoned pull leaves the capture distrusted. The old 'while recon waits for FEL' advice never reached recorded state. Pinned by a new test in test_bench.py. Reviews surfaced two recon follow-ups: #357 (a Ctrl-C during the pull leaves the refresh marker set) and #358 (usb-drop-recon expects a marker that recon clears). Both affect those scenarios in the coming campaigns. Next: the planner merges #349; then the D10S campaigns as planned above.
