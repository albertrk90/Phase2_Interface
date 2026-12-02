# Onboarding video: production notes (2 Dec 2026)

Script: `docs/plans/2026-12-02_onboarding_video_script_v0.3.md` (footage directions, captions, rules).
Narration: `narration_v0.3/segment_1.txt` to `segment_8.txt`, one file per segment, taken verbatim from v0.3 (810 words, about 6¼ min at 130 words per minute).

## The file the app plays
- **Name:** exactly `intro_to_study.mp4`.
- **Where:** `Phase2_Interface\media\intro_to_study.mp4`. `twin_link\start_twin_trial.ps1` passes that folder to the app (`-s4MediaDir`) whenever the file is there. It is outside the build, so a rebuild cannot remove it. `*.mp4` is git-ignored; the video is not committed.
- **Format:** MP4 (H.264 video, AAC audio). 1920 × 1080, 16:9, constant 30 fps, yuv420p; audio 48 kHz stereo. Not HEVC/H.265, not variable frame rate. The app plays it into a 1920 × 1080 texture with Unity's VideoPlayer; audio goes straight to the default output device.
- **Ending:** end on a held final frame (2–3 s, e.g. the caption from segment 8). Continue appears only after the video has played to the end; the last frame stays on screen.
- **If the file cannot be played**, the app logs `onboarding_video_error` and falls back to the 8 s stand-in, so the session never gets stuck. Check the log after the first test.

## Narration
- One synthesised voice and one setting for all segments. Record the tool, voice name and settings in `narration_v0.3/VOICE.txt`, so any segment (especially 6) can be regenerated identically.
- One audio file per segment (`segment_1.wav` …); lay them over the footage, and let segment lengths follow the audio.
- **Segment 6, second paragraph:** the SAGAT familiarisation text, word for word. Do not edit it. If the protocol text ever changes, regenerate segment 6.
- "RegoLight": REG-oh-light, as in regolith (confirmed 2 Dec). Check "Lunar Lantern". About 130 words per minute; slightly slower for segment 6.

## Footage
- Launcher `start_twin_trial.ps1` (2D), a development ID such as **P950**, entered by Facilitator B on their console (since 2 Dec the participant does not type it). Never a study ID (P01–P24) or a pilot ID (P901–P924).
- Record the participant window only, 1920 × 1080. Facilitator pages off screen.
- Questions on screen must be the generic practice items ("Sample question"), never a bank question.
- Do not record the 8 s onboarding stand-in at the start of the P950 session.
- No facilitator pages, no other sessions, no SAGAT bank.

## Saving
- Keep the sources together outside Git (for example OneDrive `Phase2_backups\onboarding_video\v0.3\`): raw footage, segment audio, `VOICE.txt`, the editing project, and a dated copy of the final MP4 (`intro_to_study_v0.3_<yyyymmdd>.mp4`).
- Copy the final MP4 to `Phase2_Interface\media\intro_to_study.mp4`.

## Check before use
1. Start `start_twin_trial.ps1` with a development ID (e.g. P927).
2. After Facilitator B's go-ahead the video plays with sound; Pause/Space and Replay work; Continue appears only at the end.
3. In the session's `session_events.jsonl`, `onboarding_video_started` shows `"stand_in":false`, and `onboarding_video_ended` follows.

## Draft v0.3 (2 Dec 2026)
- **Recording:** `media/raw/2026-12-02 16-13-13.mkv` (OBS, Window Capture with the "Windows Graphics Capture" method; the default method froze on the first frame), session `S4-P951-01` with automatic facilitators. P950's earlier session was abandoned (the first recording was frozen).
- **Built with** `python -I docs/onboarding_video/build_video.py --raw <mkv> --voice media/draft_voice --out media/draft_v0.3` (about 1 min). The cut list (EDL) in the script refers to that recording; a new recording needs a new EDL (cut points come from the session's `session_events.jsonl`, which matched the video to within about a second).
- **Output:** `media/draft_v0.3/intro_to_study.mp4` (362.6 s, H.264 constrained baseline via OpenH264 8 Mb/s, AAC 192 kb/s, 1920x1080, 30 fps), also copied to `media/intro_to_study.mp4`, so the app now plays the DRAFT. Remove it, or replace it with the final, before any pilot.
- **After Effects kit:** `media/draft_v0.3/kit/`: `clips/` (every cut piece, clean, no captions or audio), `audio/` (draft WAVs + VOICE.txt), `captions.srt`, `edl.json`.
- **With the final voice files:** put `segment_1.wav` ... `segment_8.wav` in a folder and re-run with `--voice <that folder> --out media/final_v0.3`; segment lengths follow the new audio.
- **Not usable from this recording:** the block intro screen (P951's block 1 is an XR block, so on the desktop it reads "RegoLight on the XR headset" with the amber development-substitute note; segment 7 uses the "Trial 1 of 12" screen instead) and the measured trial's questions (real bank items; segment 6 uses the practice questions only). For the final, record the block intro either with `-XR` or with an ID whose block 1 is a 2D block.
- **Encoder:** `h264_nvenc` needs NVIDIA driver 610 or newer (this laptop's is older), so the script uses OpenH264 without frame skipping.
