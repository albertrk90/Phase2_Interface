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

## Later (user request, 30 Nov)
- **Facilitator trial timeline:** a visual box on the A and B consoles for the trial in progress. It shows a number line of the 16 placements with:
  - the active CDP positions and each CDP's deviation details;
  - the scheduled SAGAT freeze;
  - progress through the trial.

  Facilitator-only.

## X4 step 1: where the XR frame time goes (P908 run, 30 Nov, 18:52)
**Run:** twin and renderers running; 2D practice, then the XR practice and 2 XR trials in the headset. That gave 69,039 headset frames at 72 Hz. Logs: `test_results/ai2_s4_20261130_185226_win64player/xr_frames.csv`.

**What worked:**
- the take-off message ("Practice run complete…", 16.5 s, until B's Headset off);
- the headset reports user presence;
- both screens were placed at the real head height (1.05 m).

**Frame timing:**

| | Median | 95th percentile |
|---|---|---|
| Frame interval | 14.3 ms | 28.6 ms |
| Unity main thread | 5.1 ms | 22.3 ms |
| Unity GPU | 0.8 ms | 2.3 ms |

- 16.2% of frames took more than 1.5× the budget; the runtime reported 0 dropped frames, because Link repeats frames.
- **Not the GPU:** only 16 of 11,185 slow frames had a GPU time over budget. The RTX has ample headroom for stereo on the Unity side.
- **About 21% of the slow frames are main-thread spikes.** For each twin image (2 views at about 15 fps) `VirtualCameraSource` decodes the JPEG and converts it to luma on the main thread, and `GetPixels32()` allocates a new array each time, so garbage collection follows. Fix: allocation-free pixel access, and check the rest of the per-frame work.
- **About 79% of the slow frames have short Unity work (median main thread 5.6 ms) but still take two refresh intervals.** The app is held up outside its own work (runtime frame pacing, or CPU contention with the twin's processes on the same laptop). The XR check without the twin (X1) had almost none (58 in 8 min).

**GPUs:**
- the twin's renderer pages (headless Edge) render on the Intel Iris Xe; Unity renders on the RTX 4080 (D3D12);
- with the twin running, the Intel's 3D engine is about 60% busy;
- `--force_high_performance_gpu` moves a renderer page to the RTX (verified with a probe page).

**Consequences:**
- In the real study the participant PC will run only the participant app; the twin and its renderers won't share the machine. Most of this contention is specific to the twin rehearsal setup.
- For a stereo twin, render both eyes in one page per camera (side by side), probably on the RTX (it has the headroom), and measure again.

**The sampler** (`Tools/xr_perf_sampler.ps1`) stopped after 20 s on a GPU-counter error. It now skips failed samples.

## X4 step 1b: decoding fix measured (P909 run, 1 Dec, 09:52)
**Run:** build from 30 Nov 19:22, which includes `f956c7d`; the twin and its renderers were running. XR practice only, 84 s in the headset (5,253 frames at 72 Hz). Logs: `test_results/ai2_s4_20261201_095231_win64player/xr_frames.csv`; sampler `test_results/xr_perf_20261201_095140.csv`.

**What worked:**
- the practice trial ran cleanly, with 19 trigger presses and none off the screen;
- the take-off message closed on B's Headset off after 15.3 s.

**Frame timing against P908:**

| | P908 (21 min) | P909 (84 s) |
|---|---|---|
| Slow frames (> 1.5× budget) | 16.2% | 17.7% |
| Frame interval, p95 | 28.6 ms | 27.5 ms |
| Unity main thread, p95 | 22.3 ms | 17.5 ms |
| Slow frames with main thread over budget | 21% | 14% |
| Unity GPU, p95 | 2.2 ms | 4.2 ms |

**Findings:**
- **The fix reduced Unity's own spikes** (main-thread p95 −4.8 ms; fewer slow frames are the app's own work), **but not the share of slow frames.** About 86% of slow frames now have short Unity work, which points to contention from the twin's processes.
- **Machine load during the run:** CPU 44% median (85% peak). Of that, the participant app took about 3%, Edge 11% (renderer pages and consoles), Python 4% and Link 5%. The Intel graphics, which the renderer pages use, was about 50% busy.
- **Memory clean-up still runs about once a second** (81 collections in 84 s, each a full collection), so something else still allocates every frame. Only 17 of those 81 frames were slow, so it is no longer a main cause; find the source with the profiler later.
- **Caveat:** 84 s against 21 min, so the small differences are indicative only.

## X4 step 2: stereo twin (1 Dec)
**Built:**
- **Twin** (`c0a444a`, local branch `albert-phase2-alpha`): a renderer page with `#p2stereo=0.075` draws both eyes side by side (1920×600). Left = the nominal camera; right = moved 75 mm along the camera's image x axis. `vcam_render.py --stereo B --high-perf-gpu`.
- **Unity** (`2be885b`, `xr-x0`): `VirtualCameraSource` splits the frame; 2D shows the left eye, the XR stereo plate both.
- **Launcher** (`e293f00`): `-XR` turns on stereo and the RTX; `-TwinMono` and `-TwinIntel` turn either off.

**Offline check:** both views at about 14.5 fps in stereo. Measured disparities match a 75 mm baseline: about 240 px for the gripper fingers at about 15 cm, about 90 px for the cubes at about 40 cm.

**P910 (stereo + RTX; session S4-P919-01), XR practice, 109 s:**
- slow frames 28.2%, frame interval p95 39.3 ms, main thread p95 28.9 ms, about 3 memory clean-ups a second;
- twin image age in the practice trial: 184 / 200 ms median (site / wrist), against 286 / 292 ms for P909, and 0 feed stalls (P909: 35). The RTX move most likely removed the contention on the Intel graphics;
- **researcher:** the site view's stereo works well; the wrist view is hard to fuse; smoothness about the same as mono, with fewer laggy moments.

**Wrist comfort:** at 41.4° for 960 px, 1 px ≈ 0.043°. The gripper (about 240 px) is about 10° of disparity and the cubes (about 90 px) about 4°, against a usual comfort limit of about 1°.
- **Decided (researcher, 1 Dec): keep the 75 mm baseline (option 3)** to match the real hardware. The researcher is checking the real Camera B's baseline; if it differs, change `--stereo` to match.

**Step 2b fixes** (`29841a7`): the fetch thread reuses its buffers; at most one twin image is decoded per Unity frame; per-step decode timing in `vcam_stats`.

**P911 (session S4-P912-01), XR practice, 61 s:**

| | P910 | P911 |
|---|---|---|
| Slow frames | 28.2% | 28.3% |
| Frame interval, p95 | 39.3 ms | 28.5 ms |
| Main thread, p95 | 28.9 ms | 18.8 ms |
| Memory clean-ups | about 3/s | about 1.3/s |
| Image age, median (site / wrist) | 184 / 200 ms | 142 / 133 ms |

- **Decode cost per image:** JPEG 9.1 ms + luma 4.1 ms (split 0.2, hash 0.1) = 13.6 ms, about the whole 13.9 ms budget. It depends on pixels, not bytes (wrist 24 KB and site 94 KB cost the same).
- About 20 images a second each make one frame late, which is the 28%. Slow frames are now mostly one refresh late (856 of 936 took 21–35 ms).
- The site view always decodes first in a frame, so the wrist view was deferred 337 times; its images were still the youngest.
- **To remove the rest:** luma as a Burst job, and the JPEG decode off the main thread (to verify in Unity 6). Twin rehearsals only; the real study's video comes from the receivers.

**Defect found (P911 relaunches), fixed in `ce19c7a`:**
- **Cause:** P911 had been used on 27 Nov (S4-P911-01 restarted by B, -02 ended by B). The ID screen offered Resume for any existing `S4-<id>-01` and reopened it although it was Closed. Each relaunch appended an application restart, an interruption and a reconciliation to the closed, voided record, then returned to Closed.
- **Fix:**
  - a closed latest session is reported as "already ended", with no Resume;
  - Resume opens the latest session, not always -01;
  - `SessionRunner.Resume` refuses a closed session before writing anything.
- **Tests:** EditMode 297/297.
- **Note:** S4-P911-01 keeps the events appended on 1 Dec (00:17 and 00:18 UTC). It is a pilot record; nothing was edited.

## Full XR block (P914, W2, 1 Dec, 11:04–11:53)
**Ran:**
- practice 1 (XR), then practice 2 (2D);
- the full XR block of 3 trials, about 13–14 min each, into the break;
- XR order correct: Headset on before each segment; the headset stayed on across the block; take-off message, then B's Headset off.

**Inspect:** zoom and pan were used on both views at 2× and 3×: site about 2,600 zoomed frames, wrist about 2,450.
- **Researcher:** both views zoom and pan well. The wrist view at 2× and 3× is essentially unusable in stereo, because zoom multiplies the disparity: the gripper goes from about 10° to about 20–30°.
- **Decided (researcher, 1 Dec): leave it as it is for now.**

**Verifier:** 21/23. Both failures are pre-existing for twin sessions; P908 and P912 fail the same two:
- `baseline_and_readiness_before_every_trial` expects facilitator confirmations, but in twin sessions the twin confirms the baseline (all 5 trials had `corol_twin_baseline`, `video_ready` and `trial_reset_complete`). The verifier predates twin sessions; update it.
- `runner_integrity_checks_pass`: the session was left open at the next block's intro.

**Headset taken off between CDPs:**
- **What happened:** the researcher wore the headset only for the CDPs and SAGAT. Link stopped the app's OpenXR session at 11:25:13 local, with short FOCUSED windows at 11:27, 11:35, 11:47, 11:50 and 11:52.
- **Effect on timing:** while the session is stopped, Unity runs at the twin-mode 30 fps cap (`S4Viewing`), so the locked 33.3 ms after minute 19.6 is not a performance result. While worn (the first 19.6 min), median 14–16 ms with 27–44% slow frames, as in the short runs.
- **The app noticed nothing.** **Decided (researcher, 1 Dec): taking the headset off during an XR trial is an interruption, and is logged.** Built in `eea0299`:
  - `XrSessionStateFeature` (OpenXR session state; enabled by every S4 build);
  - the headset counts as off when the view is not VISIBLE or FOCUSED for 0.5 s;
  - session events `xr_headset_off_during_trial` / `xr_headset_on_again`;
  - during a running XR trial, a `headset_removed` interruption, reported by the system: the trial pauses, A and B confirm and resume.
- **Tests:** EditMode 298/298, S4 script 23/23, XR-desktop script all pass. **Not yet tested with the headset.**
- **Headset tests (1 Dec):**
  - **P916:** the interruption opened 0.5 s after removal, the twin paused, and "headset on again" was logged. But the resume failed: the consoles were offered "Site ready" / "Ready", yet no click reached the relay's queue, and the relay did not log refused clicks. The cause is unknown. Added in `06e9c3d`: refused clicks and sync gaps in the relay log; relay state and late syncs in the player log; a console-state error can no longer stop the sync.
  - **P918: worked end to end.** Off at 02:18:33 (INT-001 opened, trial paused); on again after 10.7 s; B ready, A ready, Resume at 02:19:00; the trial continued. No refused clicks; the only sync gap was 1.8 s on the ID screen.
  - The paused headset view is by design ("Paused by the experimenter. Please wait.").
- **Open:** `headset_removed` is not in the protocol's replacement-eligible categories. Whether such a trial can be replaced is a researcher decision.

## X4 step 3: decode off the main thread, tried and set aside (1 Dec)
**Probe:** `DownloadHandlerTexture` decodes a 1920×600 JPEG on Unity's worker thread: 0.3 ms of main thread, against 19 ms for `LoadImage` in the editor.

**Built** (`39fe3e4`): fetch with `DownloadHandlerTexture` (no mipmaps); luma, eye split and hash on a worker thread; `Update` publishes. PlayMode test: identical eyes to the old path.

**Measured:**

| | P911 (main thread) | P920 (async) | P922 (async) |
|---|---|---|---|
| Slow headset frames | 28.3% | 14.2% | 12.3% |
| Main thread per image | 13.6 ms | 0.7 ms | 0.6 ms |
| Images shown per view | ~10/s | ~7/s | ~7.5/s |
| Fetch and decode per image | – | ~100 ms | ~90 ms |
| "Image not current" shown | 0% | 27% | 11% |
| Shown image age, median / p90 | 145 / 206 ms | 285 / 506 ms | 238 / 378 ms |

**Decided:** the participant-visible status matters more than headset frame timing, which Link hides and the researcher did not notice. The researcher reported delayed statuses as abundant. **The main-thread decode is the default again** (`f49bc18`); the async path is behind `-vcamAsyncDecode`.

**If smoother headset frames are wanted later:** send raw luma from the renderer pages, so no JPEG is decoded at all; or overlap the requests on the async path.

**Wrist camera field of view** now matches the real Camera B, 97.1° × 70.6° (twin `b5b5d08`). The real Camera B baseline is 74.8 mm (calibrated), so the twin's 75 mm matches. Mount: keep the twin's numbers (95 mm to the side, 150 mm back from the pad centre, about 23° tilt, about 18 cm lens to pads) unless the researcher builds otherwise.

**Verifier** (`e73abd0`): twin sessions pass the per-trial reset check on the twin's own baseline.

## Next (X4)
1. ~~Main thread: allocation-free twin image decoding, then measure again.~~ Done (P909, above).
2. Stereo twin: two eyes per renderer page (side by side, 75 mm apart), with the renderer pages on the RTX; Unity splits the image into the left and right eye; measure.
