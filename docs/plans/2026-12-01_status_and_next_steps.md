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

## Next, in priority order
1. **SAGAT pre-pilot checks:** ~~the five-option screen (visual check)~~ done 2 Dec (P925, RG-L2-01: no issues); ~~sets 5 and 6~~ decided 2 Dec (researcher): **keep both as they are** for the twin pilots, flagged `sagat_set_pending_validation_<set>`; keep or replace before protocol lock.
   - **Tabled for a proper discussion (2 Dec, researcher):** real-robot access may be delayed, so data collection may have to run on the digital twin. That would probably need physics in the twin, so that questions such as sets 5 and 6 (downstream obstruction, post-release settling) can be answered. Discuss before any work on it (researcher, Claude, possibly ChatGPT).
   - **To do (2 Dec, researcher):** the text introducing an XR block overlaps on the screen before the block starts. **Fixed 2 Dec, live-checked in P926 (no overlap):** the 2D "Please put on the headset" screen (`S4XrPresentation.XrWaitGUI`) was drawn over the participant screen with `Texture2D.blackTexture`, which is transparent black, so the screen underneath showed through. It now uses an opaque texture. S4 player rebuilt.
2. **Onboarding video:** review script v0.2 and record (ID P950).
3. **Dress-rehearsal pilot on the twin** with a real participant (pilot IDs P901-P924; P923 and P924 unused so far today).
4. **Real-robot track (depends on Mohsi's approval):** real lantern errors, CDP ranges, live stereo feeds into the XR build, Camera B mount (being built by the researcher: suggested 95 mm to the side, 150 mm back from the pad centre, about 23 deg tilt), the parked ~300 ms freeze issue.

## Loose ends
- The old S3 and S3.1 scripted checks are stale (fail without recent changes); update or retire them.
- XR tests need the launcher's `-XR` switch; without it, XR trials and practice are shown on the desktop.

## Housekeeping
- Pilot sessions used today: P909-P922.
- Line-ending-only changes in the Unity settings assets were discarded.
- Pushed at the end of the day: root, Unity (`master` and `xr-x0`), twin `albert-phase2-alpha` (GitLab). OneDrive bundle refreshed.
