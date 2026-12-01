# Phase 2: status and next steps (end of 30 Nov 2026)

This is the resume point for the next session. Everything is simulation only; no robot was involved.

## Done today

### 1. Restart hang fixed (Unity `a062a12`, on `master`)
**Fixes:**
- HOME, the next trial's reset to the starting layout, and the session-end HOME now wait for the move the twin is still making. They are re-sent only after a "busy" reply.
- Late placement results are logged under the trial that asked for them.
- Both facilitator pages say "Waiting for the robot to finish its current move".

**Live test (pilot run under study ID P05):** restart trial, restart block and end session, each pressed mid-placement, all completed without help, with 0 rejected requests. The P05 data and all its traces were deleted afterwards.

### 2. XR (branch `xr-x0`; not merged, not pushed)
Details and measurements are in `docs/plans/2026-11-30_XR_X1_and_D6_screen_size.md`.

**Setup:**
- Quest Link over USB; the Meta Horizon Link app is installed.
- OpenXR runtime = Link, set machine-wide (HKLM) through the user's UAC prompt.
- XR packages are bundled with the editor; input handling is set to Both.

**Stages:**
- **X1:** a stereo Camera A recording on a world-locked screen in the headset. 3D and comfortable at 72 Hz.
- **D6 decided:** the video is **41.4°** wide in both conditions. 2D station: **HP E24m G4** at **450 mm**, plate at its native 1238 px.
- **X2:** the real Site Window drawn as a **virtual monitor** at the 2D angles (60.7° wide):
  - a stereo plate under the UI;
  - controller ray and trigger as the mouse, with the 2D cursors;
  - F8 re-centres;
  - ray input keeps working when a facilitator console takes window focus.
- **X3:** XR only for XR trials (decided):
  - the headset is on for the **whole XR block**;
  - B confirms **Headset on**;
  - the trial waits for the headset view;
  - at the end, the headset shows "Practice run complete / This part of the session is complete · You may take off the headset" until B clicks **Headset off**, or the headset reports it was taken off;
  - Survey B and everything else are 2D;
  - launcher: `twin_link\start_twin_trial.ps1 -XR`.
- **X4 step 1 (measurement, P908):** Unity is **not GPU-bound** (GPU p95 2.3 ms). 16% of headset frames missed 72 Hz; Link hid them, with 0 dropped. About a fifth of those were main-thread stalls from garbage created by the twin image decoding, now **fixed** (`f956c7d`, identical output, tested). The rest look like contention from the twin's processes on the same laptop. The twin's renderer pages run on the Intel graphics, which is about 60% busy.

## Verification (30 Nov)
- **EditMode:** 295/295. C09 had to be regenerated after a −2.8 s Windows time sync at 16:25.
- **PlayMode:** `CorolBusyRestartTests` 4/4 and `VirtualLumaTests` 2/2.
- **Scripted S4 session:** 2D 24/24 (verifier 23/23); with `-swXRDesktop` 26/26, including the XR order checks.
- **The old S3 and S3.1 scripted checks are stale:** they fail identically without today's changes (31/57). They predate the 23 Nov minimal presentation; update or retire them.

## Commits (none pushed)
- **Unity `master`:** `a062a12` (restart fix).
- **Unity `xr-x0`:** `e541d8e` … `f956c7d` (XR X0–X4 step 1).
- **Root:** `043b97d`, `8aa11ee`, `a7d81ee`, `da1bd98`, `85c0212`, `74f9514`, and this note.

## Next, in priority order
1. ~~**Short headset run** to measure the decoding fix.~~ **Done 1 Dec (P909):**
   - main-thread p95 fell from 22.3 to 17.5 ms;
   - slow frames stayed at 17.7%, mostly from contention with the twin's processes;
   - details in the XR notes, section "X4 step 1b".
2. ~~**X4 step 2, stereo twin.**~~ **Built and measured 1 Dec (P910, P911):**
   - stereo works; the 75 mm baseline is kept (researcher's decision);
   - the wrist view is hard to fuse;
   - twin images are younger, with no stalls;
   - remaining slow frames come from the main-thread JPEG decode;
   - a closed-session resume defect was found and fixed.

   Details are in the XR notes, section "X4 step 2". Pending: the real Camera B baseline (researcher checking), and optionally the off-main-thread decode.

   *Original plan:*
   - both eyes per renderer page, side by side, about 75 mm apart; Unity splits the image into left and right;
   - renderer pages on the RTX (`--force_high_performance_gpu`, verified with a probe page);
   - measure again.
3. **Before merging `xr-x0` into `master`:** a full XR block (3 trials) in the headset, plus zoom and pan in Inspect, which hasn't been tried yet. Then decide whether to push.
4. ~~**Later (user request, 30 Nov):**~~ **Built 1 Dec (Unity `bf70753`; live check with the study protocol pending):** a facilitator **trial timeline** box. It shows a 16-placement number line with the active CDPs, their deviation details and the scheduled SAGAT freeze; facilitator-only.
4a. ~~**Later (user request, 1 Dec):**~~ **Built 1 Dec (Unity `bf70753`; live check pending):** on both facilitator consoles, show **two boxes for the training phase** (the two practice runs), like the four block boxes shown for the trials:
   - the two training boxes are visible during training and disappear when training finishes;
   - the four trial-block boxes stay visible throughout the session.
5. **Still open from 27 Nov:**
   - onboarding video review and recording (P950);
   - SAGAT pre-pilot checks (the five-option screen; sets 5 and 6).

## Housekeeping
- Use pilot IDs (P901–P924) or development IDs (P900, P925–P999) for tests; never study IDs.
- Pilot sessions from today: P905 (stuck at Continue, before the focus fix), P906, P907 (if used), P908.
- Study-ID request traces from before 27 Nov remain in the twin's object log (P01, P02, P03, P06, P07) and ledger (P01). Their deletion was not requested.
- The twin from the P908 run may still be running. Close its windows, or the next launch reports the ports as in use.
