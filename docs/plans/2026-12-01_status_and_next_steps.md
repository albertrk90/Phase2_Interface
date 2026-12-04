# Phase 2: status and next steps (end of 1 Dec 2026)

Resume point for the next session. Everything is simulation only; no robot was involved.
The previous note is `2026-11-30_status_and_next_steps.md`; XR details and measurements are in `2026-11-30_XR_X1_and_D6_screen_size.md`.

## Where we are
The complete experiment runs end to end on the COROL twin in both conditions (2D and XR). Practically everything for a pilot on the twin is in place.

## Done on 1 Dec
- **XR measurements:** P909 (decode fix), P910 and P911 (stereo twin). Twin renderer pages now run on the RTX.
- **Stereo twin (X4 step 2):** both eyes per renderer page, 75 mm baseline (kept by the researcher's decision). The wrist view is hard to fuse; 2x and 3x Inspect zoom on the wrist view is unusable in stereo (accepted for now).
- **Wrist camera field of view:** matched to the real Camera B (97.1 x 70.6 deg), twin `b5b5d08`.
- **Full XR block (P914):** Inspect zoom and pan work in XR.
- **Headset off during an XR trial:** logged and treated as an interruption (`headset_removed`), not replaceable for now. Tested in P918 (worked); P916's resume failure is unexplained, and logging was added.
- **Closed sessions are never resumed;** Resume opens the participant's latest session.
- **Verifier:** twin sessions are accepted for the per-trial reset check.
- **`xr-x0` merged into Unity `master`** (`d7e8d2b`).
- **Off-main-thread decode (X4 step 3):** built, but it raised "Image not current" to 11-27% of the time, so the main-thread decode stays the default (async behind `-vcamAsyncDecode`).
- **Facilitator consoles:**
  - training boxes during setup and training, then a one-line strip across the full width;
  - trial timeline: 16 placements, grey dots with the current one green, diamonds for active CDPs with their variation underneath, SAGAT tag above;
  - block boxes with thicker bars labelled Trial 1 to 12 across the session.

  Live-checked in P917 and P921.

## Before pilot operations (researcher decisions, 4 Dec)
**Twin dress-rehearsal pilot**
- [x] **Onboarding video:** the 4 Dec version is not final but acceptable for the pilots. Final cut later (to do).
- [x] **Pilot IDs freed:** P901-P924 cleared. 20 session folders and 19 allocation-register entries moved to `twin_link/runs/archive_cleared_pilot_ids_20261204/` (with the register as it was before and a README). P925, P926 and the development IDs kept. The twin's request ledger and host logs are not per-ID and were not touched. P901-P924 still mirror P01-P24's schedule entries on the twin.
- [ ] **XR check before the pilot** (`-XR`, Quest Link): to do, later.
- [x] **"Image not current" without the darkening:** live-checked by the researcher.
- [ ] **Facilitator run sheet** (who is A and who is B, the windows, what to do on a failure; Start-from for recovery): to do.
- [x] **The unrecalled issue from the P954 video run:** closed.

**Before data that counts**
- [x] **CDP variations are in place (checked 4 Dec).** The twin applies placement errors at the active CDPs, backend-only, from `variation_schedule_v2.json` (v2.1, 26 Nov): study IDs P01-P24 get their own entries, pilot IDs P901-P924 mirror them, and development IDs get the DEV entry of their CDP pattern. Evidence: twin baseline records, e.g. P921 B1-T1 = entry P21/A/T1 (error at P14); P957 and P958 = DEV/early-late/late (errors at P05 and P14). Practice runs stay nominal. The interface's protocol still says "fully nominal" (file name, 18 Nov note, scenario IDs `*-TRIAL-NOMINAL`, empty `variations`) because the errors are backend-only; those labels are stale and misleading.
- [ ] **Finalise which variations the study uses** (ranges and bands per CDP): to do.
- [ ] **Rename the stale "nominal" labels** in the interface protocol (file name `phase2_s41_corol_regolight_nominal_taught.json`, the 18 Nov note, scenario IDs `*-TRIAL-NOMINAL`, empty `variations` explained) so they no longer suggest the trials are nominal (researcher: yes, 4 Dec). Touches the launcher, tests and the definition content ID: do it with the protocol tidy-up.
- **S4.1 discrepancies D1-D10 (researcher, 4 Dec):** all accepted as recorded. D2: Inspect stays OFF during the watching interval before a SAGAT freeze (as built; Inspect outside CDPs stays available). D5: speech is a fallback only.
- [ ] **SAGAT sets 5 and 6:** validate after the twin has physics.
- [ ] **Twin physics: NEXT.** Researcher (4 Dec): physics must be good enough to serve as ground truth for scoring; both architectures; installs approved; on our branch only (the twin's owner need not be consulted). Read-only survey done 4 Dec. ChatGPT prompt for the design discussion: `docs/plans/2026-12-04_twin_physics_chatgpt_prompt.md`. ChatGPT's brief received; read with Methodology V18 (`docs/methodology/`, not committed). Decision draft: `docs/plans/2026-12-04_twin_physics_decisions.md` (conflicts C1-C7 between V18 and the twin, proposals P1-P14, open questions). Elements are 3D-printed TPU (V18 says PLA); spares exist for bench tests. Key facts: elements are scripted (rest at first contact, snap back to nominal at the next placement, so no carry-over); the SAGAT freeze state depends only on the scheduled error (1 s look-only interval, Inspect off), so its ground truth could be precomputed offline.
- [ ] **Ethics approval:** pending. **Protocol lock:** later.
- **Speech input:** a fallback only, if there is time (S4.1 D5 stays open on that basis).
- **FFmpeg licensing review:** dropped (no distribution).

## Next, in priority order
1. **SAGAT pre-pilot checks:** ~~the five-option screen (visual check)~~ done 2 Dec (P925, RG-L2-01: no issues); ~~sets 5 and 6~~ decided 2 Dec (researcher): **keep both as they are** for the twin pilots, flagged `sagat_set_pending_validation_<set>`; keep or replace before protocol lock.
   - **Tabled for a proper discussion (2 Dec, researcher):** real-robot access may be delayed, so data collection may have to run on the digital twin. That would probably need physics in the twin, so that questions such as sets 5 and 6 (downstream obstruction, post-release settling) can be answered. Discuss before any work on it (researcher, Claude, possibly ChatGPT).
   - **To do (2 Dec, researcher):** the text introducing an XR block overlaps on the screen before the block starts. **Fixed 2 Dec, live-checked in P926 (no overlap):** the 2D "Please put on the headset" screen (`S4XrPresentation.XrWaitGUI`) was drawn over the participant screen with `Texture2D.blackTexture`, which is transparent black, so the screen underneath showed through. It now uses an opaque texture. S4 player rebuilt.
2. **Onboarding video:** ~~review script v0.2~~ **v0.3 reviewed 2 Dec** (`docs/plans/2026-12-02_onboarding_video_script_v0.3.md`: checked against the minimal interface; Retry removed; researcher decisions recorded). **Draft video built 2 Dec** (`media/draft_v0.3/`, recorded as P951; see `docs/onboarding_video/README.md`): draft Windows voice, After Effects kit. Next: the researcher reviews the draft, makes the final voice files, and edits in After Effects or re-runs `build_video.py`. `media/intro_to_study.mp4` is the DRAFT: replace it before any pilot.
   - **Done 2 Dec (live-checked, P924): Facilitator B enters the participant ID** on their console; the participant no longer types it (the participant screen shows a waiting screen instead). Script narration is unaffected; the recording notes change.
   - **4 Dec: newer video live-checked (P954).** `media/intro_to_study.mp4` replaced by the researcher (58 MB, 4 Dec 09:28; H.264 Main 1920x1080 29.97 fps, AAC 48 kHz stereo, 208.4 s). `S4-P954-02`: `stand_in:false`, `onboarding_video_ended` after the full 208.37 s, Continue, then practice 1 started. Playing to the end and Continue now confirmed. `S4-P954-01` was restarted by Facilitator B after 68 s (Replay/Pause/Resume logged; release logged `robot_home: FAILED`). The researcher hit an issue on the way but could not recall it (closed 4 Dec).
   - Interface wording changed with it (researcher, 2 Dec): participant text says "element", not "brick" (recovery notices, `Element held`), because Lunar Lantern plates see it too.
3. **Dress-rehearsal pilot on the twin** with a real participant (pilot IDs P901-P924, all free again since 4 Dec). See "Before pilot operations" above.
4. **Real-robot track (depends on Mohsi's approval):** real lantern errors, CDP ranges, live stereo feeds into the XR build, Camera B mount (being built by the researcher: suggested 95 mm to the side, 150 mm back from the pad centre, about 23 deg tilt), the parked ~300 ms freeze issue.

5. **Done 4 Dec, live-checked (P956, P957): Facilitator B's "Start from" drop-down replaces Restart.** Live: practice 1 -> Trial 2 (T1 skipped), Trial 3 -> Trial 2 (T2, T3 void, B1-T2-R1 ran), -> Trial 12 / 11 (the trials between skipped). Added after the live check (researcher): a small status line under each trial box (done / in progress / skipped / stopped / not run; from the runner's records, `TrialSlotStates`), block and practice tags Skipped / Stopped / Not run / Incomplete (a block is Done only when every trial completed; P957's block 1 showed Done after a jump), the confirm button reads just "Confirm". Entries: Beginning (new session, onboarding video; as the old session restart), Practice 1, Practice 2, Trial 1-12 (current one marked); pick, then Go and Confirm. Researcher decisions (4 Dec): going back voids every attempt from that point on (`void_start_from`, kept in the log) and runs it again with the same plan (`-R<n>`); going forward marks the trials passed over `skipped_by_facilitator` (the integrity check `completed_measured_trials` then fails, honestly); no replacement limits; a running trial stops first; A's go-ahead before the next trial. Runner action `start_from` (B only; events `start_from_requested`, `started_from`); `restart_trial` / `restart_block` / `restart_session` removed. `StartFromTests` 7/7 (replace `RestartTests`); EditMode 300/302 (2 = stale C09 clock reference after a reboot); S4 player rebuilt; `run_session.ps1 -Script` 23/23. Original note: ~~Facilitator B "start from" drop-down.~~ On the B console, a drop-down to start at Practice 1, Practice 2, Trial 1 ... Trial 12, then remove the existing restart feature, which this would make redundant (check what restart covers first).
6. **Done 4 Dec, live-checked by the researcher: the participant view no longer darkens a late image** (researcher: text label only). `SiteWindowUi.DimStaleImage = false` (true restores the old dim); the status text ("Image not current" / amber "Video interrupted · n s") and the amber plate frame stay; the "Video unavailable" veil is unchanged. The researcher-only commissioning view keeps its dim and its three checks. S4 player rebuilt; `run_session.ps1 -Script` with `verify_s4_session.py` 23/23. Original note: ~~remove the darkening of a delayed video.~~ When a view is late ("Image not current"), the participant view dims (`SiteWindowUi.StaleDimAlpha`, faded in over `StaleFadeS`); the researcher finds it very annoying. It is the staleness cue, so decide what (if anything) replaces it (e.g. the text label only). The commissioning checks `stale_image_not_current_and_dimmed`, `interrupted_shown_with_duration` and `live_again_dim_removed` (`CommissioningScript.cs`) test the dimming and would need updating.

## Loose ends
- ~~The old S3 and S3.1 scripted checks are stale~~ **retired 2 Dec** (researcher decision). They test the standalone Site Window, which participants no longer use; on 2 Dec the S3 run hung after its Retry step. Marked in the Unity README and `run_site_window.ps1`; code and past evidence kept as history (the shared plate helpers live in `S3Script.cs`, so the files stay). Their Inspect coverage is ported to the S4 scripted run (`S41Script.cs`: other camera, click-zoom 2x, drag-pan, 3x and 2x buttons, then Allow from the zoomed view); 4 new checks pass, S4 run all checks plus `verify_s4_session.py` 23/23 (`test_results/ai2_s4_20261202_150626_win64player`). Recover was already covered. **Deliberately not covered (researcher, 2 Dec):** Retry is not part of the participant workflow (the button has been hidden since 23 Nov; decision points still carry `retry_available: true`, which participants cannot reach). A rejected nudge is kept as the backend's error/safety response, not a study feature; EditMode tests cover it.
- XR tests need the launcher's `-XR` switch; without it, XR trials and practice are shown on the desktop.

## Housekeeping
- Pilot sessions used today: P909-P922.
- **3 Dec (evening):** screenshot runs for the onboarding video (2D, manual facilitators): development sessions P952, P953 (twice: `-01`, `-02`) and P955, none completed. The researcher's **second draft video** is in `media/intro_to_study.mp4` (38.6 MB, 3 Dec 18:49); P955 confirmed it plays (`onboarding_video_started`, `stand_in:false`); the app was closed during the video, so playing to the end and Continue are not yet checked. Next unused development IDs: P959 and up (P954, P956, P957, P958 used 4 Dec; P958 = end-of-day trial run: practice, jumps forward and back, nothing refused).
- Line-ending-only changes in the Unity settings assets were discarded.
- Pushed at the end of the day: root, Unity (`master` and `xr-x0`), twin `albert-phase2-alpha` (GitLab). OneDrive bundle refreshed.
