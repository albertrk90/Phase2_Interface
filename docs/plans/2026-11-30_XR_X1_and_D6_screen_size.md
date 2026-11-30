# XR X1 and decision D6 (screen size), 30 Nov 2026

## XR decisions (user, 30 Nov)
- **Platform:** PC VR over Quest Link (USB cable), as a Windows build. XR is switched on at runtime, never at application start. The plan is one app process that switches XR on and off per block.
- **Video:** a stereo twin (two virtual cameras about 75 mm apart), if the GPU cost is acceptable (to be measured).
- **Live cameras:** not needed now. XR builds must accept the real stereo RTSP feeds later through the same source interface.
- **Session flow:**
  - Survey B is answered with the headset off.
  - No comfort or cybersickness questionnaire.
  - The onboarding video is watched on the PC.
- **Distance:** the participant is about 50 km from the robot. The Link cable only joins the headset to the participant PC. Video and requests cross the university network in both conditions alike, so the network's latency and jitter must be measured before pilots.

## Setup (30 Nov)
- **Meta Horizon Link** 208 is installed. Connection test: USB 3, 2.0 Gbps, compatible.
- **OpenXR runtime:** Link was made the machine-wide runtime with the user's admin approval: `HKLM\SOFTWARE\Khronos\OpenXR\1\ActiveRuntime` = `C:\Program Files\Meta Horizon\Support\oculus-runtime\oculus_openxr_64.json`. The Link app still shows its "not default" banner; ignore it.
- **Headset developer mode:** not checked and not needed for Link. The headset cannot join uni Wi-Fi; use a phone hotspot for updates.
- **Unity, branch `xr-x0`:**
  - Packages: OpenXR 1.16.1, XR Management 4.6.1, XRI 3.3.2 and Input System 1.20.1 (bundled with the editor).
  - Input handling is set to Both.
  - The OpenXR loader is assigned for Windows with initialise-on-start OFF, so the 2D players never start XR.
  - The Oculus Touch profile is on; rendering is single-pass instanced.

## X1 result (development check: real Camera A stereo recording, no twin, no robot)
- **Player:** `Builds/XR_X1/Phase2XR_X1.exe`, built by `XrBuild.BuildX1Player`.
- **Keys:** R re-centres, M toggles mono/stereo, 1/2/3 sets the width to 34 / 41.4 / 50°, Esc quits.
- **Researcher's impression (Albert):**
  - the stereo looks 3D, and M switches to mono as expected;
  - comfortable over a few minutes;
  - the screen stays world-locked;
  - 34° looks a bit small; 42° and 50° look better.
- **Frame timing at 72 Hz** (`test_results/xr_x1_20261130_152317`, 8.3 min):
  - median frame 14.0 ms, p95 16.7 ms;
  - 58 frames over 1.5× the budget; 4 frames dropped by the runtime;
  - the same at every size.
- **Not yet measured:** the frame time with the twin renderers running on the same GPU.

## D6: decided (30 Nov)
- **XR screen width: 41.4°** at 2 m (1.51 m wide).
- **2D station:**
  - **HP E24m G4** (23.8 inch, 1920 × 1080, 0.2745 mm pixel pitch; check the spec sheet);
  - eyes **450 mm** from the screen surface; measured, with the chair and table positions marked;
  - the 1238 px plate at native size is 340 mm wide, which is 41.4° at 450 mm.
- **Result:** both conditions show the video at the same angular size. 2D stays pixel-exact; XR shows about 1035 headset pixels across (Quest 3, about 25 px/deg), a small loss of detail to report as a limitation.
- **The HP EliteDisplay E242** (1920 × 1200) would give 40.8°. It is not used: the Site Window layout is checked at 1920 × 1080.
- **Proposed rule (not yet decided):** XR reproduces the 2D station's angular geometry. The whole 1920 px monitor spans about 61° at 450 mm, so the XR View and Adjust panels and the Desk sit at the same angles as on the monitor.
- **Caveat:** the comfort check lasted minutes, but an XR block is 12 trials. Bigger screens mean more stereo disparity. Check comfort in the first pilot.

## Decided (30 Nov, later)
- **XR reproduces the 2D station's angular geometry.** The whole 1920 px Site Window spans 60.7° (the HP E24m G4 at 450 mm) and the plate 41.4°.
- **P05 test data** was deleted at the user's request: the session, the register entry, the relay log, the host run, and its lines in the twin ledger and object log. Other study IDs' request traces remain in the twin's logs (P01, P02, P03, P06, P07), because their deletion was not requested.

## X2: the Site Window as a virtual monitor (built 30 Nov; headset test pending)
- **Start:** any Site Window player with `-swXR`. `-swXRDesktop` runs without a headset, with the mouse as the ray.
- **What the headset shows:** the unchanged interface drawn into two 1920 × 1080 render targets:
  - **base:** the surround and the mono plate;
  - **UI:** the canvas, transparent outside the controls.

  They are shown on a flat surface 2 m away: 2.34 × 1.32 m, 60.7° wide.
- **Stereo:** a stereo video surface lies exactly over the plate image, with the view's own crop, zoom and pan. The UI surface is in front of it, so frames, dimming and veils still cover the video.
- **Input:**
  - the controller ray and trigger replace the mouse through the EventSystem (`XrPointerInput`), so the path is identical to 2D;
  - either hand: the hand that pulls its trigger becomes the pointer;
  - the thumbstick is unused;
  - **click stabilisation:** while the trigger is held within 1° of the press point, the cursor stays at the press point, so hand tremor cannot turn a click into a drag.
- **Recentre:** F8 on the PC keyboard.
- **Changes to existing code (layout only; the 2D path is unchanged):**
  - `SiteWindowUi` lays out on a "surface": the screen in 2D, a render target in XR (`RenderTo`). The docked facilitator console is never part of the render-target surface.
  - `SupervisoryVideoView.Fit` uses its camera's render target size.
  - `S3Session` sets the plate viewport from the surface and exposes `BackgroundCamera`.
- **Logs:** `xr_events.jsonl` (setup, placement, trigger presses with their surface pixel, hand changes) and `xr_summary.json` (frame timing, runtime-dropped frames, presses), both in the session folder.
- **Desktop check (S3 player):** the layout is correct and the stereo plate is aligned in the frame; overlays draw over the video.
- **Regression:** EditMode 295/295, after regenerating C09 following a −2.8 s Windows time sync at 16:25. The S4 player passes its scripted check 24/24 and the verifier 23/23.
- **Stale old scripts:** the S3 and S3.1 scripted checks fail the same way with and without X2 (S3.1 31/57; S3 stalls after step 8). They predate the 23 Nov minimal presentation, which hides the keys and the step card they expect. They are not a regression, but they need updating or retiring.
- **Known approximation:** uGUI stores alpha squared in the transparent target; the compositor takes its square root, which is exact for one layer and close for stacked translucent layers.

## Next
- **X2 headset test:** legibility of the smallest labels (Quest 3 about 25 px/deg against the surface's about 31 px/deg), ray clicks on the keys, and zoom/pan on the plate with the trigger.
- **X3:** XR switches on and off per block inside the S4 session app, with SAGAT, interruptions and restarts in XR, and the mirror for Facilitator B.
- **X4:** a stereo twin (with a measurement of its GPU cost) and later the live stereo cameras through the same source path.

## X2 headset test and fixes (30 Nov, evening)
- **S3 player in the headset (Albert):** works; the ray appears and clicks work. Zoom and pan were not tried.
- **"Not exactly the 2D interface":** that test ran the old S3 prototype. XR now runs inside the real S4 session player (`start_twin_trial.ps1 -XR`), and the headset draws the 2D cursors (arrow, Inspect magnifier, drag cross) at their on-screen size.
- **S4 run P905: stuck at Continue after the onboarding video.** Starting the video from B's web console took window focus from the participant app. uGUI's StandaloneInputModule ignores the pointer while the window is unfocused (the log shows 32 presses on Continue and no clicks). Fixed: while the headset view is live, the EventSystem stays focused (logged).

## X3: XR only for the XR trials (decided and built 30 Nov)
- **Researcher decisions:**
  - all setup and training are 2D, except the XR practice run;
  - the headset is on for the **whole XR block**: from the reset of its first trial to its last trial's "trial complete" screen;
  - **Facilitator B confirms "Headset on"** before the headset view starts.
- **Flow:**
  1. The participant's 2D screen says "Please put on the headset". B's console shows "XR trials next … Headset on" (two clicks).
  2. The headset view starts, and the XR trial can start only once it is live.
  3. At the end of the block, the view returns to the 2D screen for Survey B, and B's console says the headset may come off.
- **If the headset is unavailable:** the app retries every 5 s and shows the reason to B; the trial waits.
- **Logs:**
  - `xr_segment_requested`, `xr_headset_confirmed`, `xr_presentation_started` / `_ended`, `xr_segment_ended`;
  - XR trials carry `trial_interface_presented: "xr"` with no substitution flag. Without `-swXR` they keep the logged Windows substitution.
- **Checks:**
  - EditMode 295/295;
  - scripted S4 session in 2D 24/24 (verifier 23/23);
  - scripted S4 session with `-swXRDesktop` 26/26: the XR trial is in the headset view, 2D trials and screens stay on the screen, and the order is verified by the new checks `s41_xr_trials_in_headset_only` and `s41_xr_headset_confirmed_before_presentation`.
- **Not yet done:** the headset test with the twin, using a new pilot ID. The XR practice run comes early in every sequence.
