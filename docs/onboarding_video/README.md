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
- Launcher `start_twin_trial.ps1` (2D), development ID **P950**. Never a study ID (P01–P24) or a pilot ID (P901–P924).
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
