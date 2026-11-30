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

## Next
- **X2:** the View and Adjust panels and the Desk in the headset, with controller ray and trigger input. No thumbstick nudging.
- **X3:** XR switches on and off per block inside the S4 session app, with SAGAT, interruptions and restarts in XR, and the mirror for Facilitator B.
- **X4:** a stereo twin (with a measurement of its GPU cost) and later the live stereo cameras through the same source path.
