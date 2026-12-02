"""Assemble the onboarding video (intro_to_study.mp4) from one OBS recording and per-segment narration (2 Dec 2026).

    python -I build_video.py --raw <recording.mkv> --voice <folder with segment_1.wav ... segment_8.wav> --out <folder>

Writes into --out:
  intro_to_study.mp4         the video, to the app's spec (H.264 + AAC, 1920x1080, constant 30 fps, 48 kHz stereo)
  kit/clips/sNN_kk.mp4       every cut piece, clean (no captions, no audio), for After Effects
  kit/captions.srt           the captions with their times in the assembled video
  kit/edl.json               the edit decision list actually used (source times, segment lengths)

The cut list (EDL) below refers to the P951 recording of 2 Dec 2026 (media/raw/2026-12-02 16-13-13.mkv), times in seconds
of that file. A new recording needs a new EDL. Segment length = narration length + a short tail; the pictures are trimmed, or
their last frame held, to fit. Nothing here touches the study protocol or the app.
"""
import argparse, json, os, subprocess, sys, wave

FF_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "unity", "Phase2Client", "ThirdParty", "downloads",
                      "ffmpeg-btbn-autobuild-2026-10-31-12-59", "extracted",
                      "ffmpeg-n9.0.2-39-g7adfbe40dc-win64-lgpl-shared-9.0", "bin")
FFMPEG = os.path.abspath(os.path.join(FF_DIR, "ffmpeg.exe"))
FONTS = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "unity", "Phase2Client", "Assets", "Phase2",
                                     "SiteWindow", "Fonts"))
FONT = os.path.join(FONTS, "IBMPlexSans-Regular.ttf").replace("\\", "/").replace(":", "\\:")
FONT_M = os.path.join(FONTS, "IBMPlexSans-Medium.ttf").replace("\\", "/").replace(":", "\\:")
BG = "0x0F1112"            # the app's background colour, sampled from the recording
W, H, FPS = 1920, 1080, 30
# the window capture has an ~8 px title-bar sliver on top and the app's content ends near row 1008: keep rows 10..1005 and put
# the 84 px left over at the bottom, where the captions go (they never cover the interface)
CROP = "crop=1920:996:0:10,pad=1920:1080:0:0:color=" + BG
CAP_Y = 996 + 22
TAIL = 0.6                 # seconds after each narration
END_HOLD = 3.0             # extra hold on the last segment (Continue appears only after the end)

# ---- the edit decision list: per segment, pieces in order; ("clip", start, end, caption or None) or ("card", seconds, title, sub)
EDL = {
    1: [("card", 6.0, "Introduction to the study", "Phase 2 · supervising a remote construction robot"),
        ("clip", 600.0, 630.0, "Your role: supervise · decide · intervene when you judge it necessary")],
    2: [("clip", 387.0, 406.0, "RegoLight · blocks on a sloped wall"),
        ("clip", 198.0, 217.5, "Lunar Lantern · plates in tilted pockets")],
    3: [("clip", 440.0, 500.0, "Site view · Wrist view   ·   Allow · Inspect · Intervene")],
    4: [("clip", 72.0, 84.5, None),
        ("clip", 98.2, 148.0, "Allow: accept the current state and continue")],
    5: [("clip", 524.0, 586.0, "Intervene → Recover element → robot holds the element → nudge → Place and release"),
        ("clip", 318.0, 326.0, "Lunar Lantern: Away from rail · Towards rail")],
    6: [("clip", 79.0, 100.0, None),
        ("clip", 252.0, 270.0, "The view returns after the questions")],
    7: [("clip", 374.0, 384.0, None),
        ("clip", 870.8, 873.0, None),
        ("card", 12.0, "4 blocks × 3 trials", "practice first · short survey at the end of each block · headset blocks use the same controls")],
    8: [("clip", 650.0, 665.0, None)],
}


def run(args):
    r = subprocess.run([FFMPEG, "-hide_banner", "-v", "error", "-y"] + args, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("ffmpeg failed: " + " ".join(args) + "\n" + r.stderr[-2000:])


def wav_seconds(p):
    with wave.open(p) as w:
        return w.getnframes() / float(w.getframerate())


def textfile(dirpath, name, text):
    p = os.path.join(dirpath, name)
    with open(p, "w", encoding="utf-8") as f:
        f.write(text)
    return p.replace("\\", "/").replace(":", "\\:")


def encode_args(crf_like=19):
    # 2 Dec 2026: h264_nvenc needs NVIDIA driver >= 610 (this laptop's is older), so the bundled software OpenH264 encoder is used
    # at a high bitrate (pieces 12 Mb/s, segments 8 Mb/s); the interface is mostly flat colour, so this is ample
    rate = "12M" if crf_like <= 18 else "8M"
    # allow_skip_frames 0 + fps_mode cfr: OpenH264 otherwise drops frames to hold its bitrate (seen: average 29.5 fps)
    return ["-c:v", "libopenh264", "-b:v", rate, "-maxrate", rate, "-allow_skip_frames", "0", "-pix_fmt", "yuv420p",
            "-r", str(FPS), "-fps_mode", "cfr", "-g", str(FPS * 2)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", required=True)
    ap.add_argument("--voice", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = os.path.abspath(a.out); kit = os.path.join(out, "kit"); clips = os.path.join(kit, "clips"); tmp = os.path.join(out, "_tmp")
    for d in (out, kit, clips, tmp):
        os.makedirs(d, exist_ok=True)

    srt, edl_used, seg_files, t_video = [], {"raw": os.path.abspath(a.raw), "voice": os.path.abspath(a.voice), "segments": []}, [], 0.0
    for seg in sorted(EDL):
        wav = os.path.join(a.voice, f"segment_{seg}.wav")
        dur = wav_seconds(wav) + TAIL + (END_HOLD if seg == max(EDL) else 0.0)
        # 1) the pieces, clean, normalised (crop/pad, 30 fps CFR)
        pieces, caps, t = [], [], 0.0
        for k, p in enumerate(EDL[seg], 1):
            fn = os.path.join(clips, f"s{seg:02d}_{k:02d}.mp4")
            if p[0] == "clip":
                _, s, e, cap = p
                run(["-ss", f"{s:.3f}", "-t", f"{e - s:.3f}", "-i", a.raw, "-an", "-vf", f"{CROP},fps={FPS},setsar=1"] + encode_args(18) + [fn])
                ln = e - s
            else:
                _, ln, title, sub = p
                tf = textfile(tmp, f"card{seg}_{k}_t.txt", title); sf = textfile(tmp, f"card{seg}_{k}_s.txt", sub)
                vf = (f"drawtext=fontfile='{FONT_M}':textfile='{tf}':fontsize=64:fontcolor=0xEDEDE6:x=(w-tw)/2:y=h/2-70,"
                      f"drawtext=fontfile='{FONT}':textfile='{sf}':fontsize=30:fontcolor=0xA8A8A2:x=(w-tw)/2:y=h/2+30")
                run(["-f", "lavfi", "-i", f"color=c={BG}:s={W}x{H}:r={FPS}:d={ln:.3f}", "-vf", vf] + encode_args(18) + [fn])
                cap = None
            pieces.append(fn)
            if cap:
                caps.append((t, t + ln, cap))
            t += ln
        # 2) the segment: pieces joined, fitted to the narration (trim, or hold the last frame), captions in the bottom strip, audio
        lst = os.path.join(tmp, f"s{seg}.txt")
        with open(lst, "w", encoding="utf-8") as f:
            f.writelines(f"file '{p.replace(chr(92), '/')}'\n" for p in pieces)
        hold = max(0.0, dur - t)
        vf = [f"tpad=stop_mode=clone:stop_duration={hold:.3f}", f"trim=duration={dur:.3f}", "setpts=PTS-STARTPTS"]
        for i, (c0, c1, txt) in enumerate(caps):
            c1 = min(c1, dur)
            if c0 >= dur:
                continue
            cf = textfile(tmp, f"cap{seg}_{i}.txt", txt)
            vf.append(f"drawtext=fontfile='{FONT}':textfile='{cf}':fontsize=30:fontcolor=0xEDEDE6:x=(w-tw)/2:y={CAP_Y}:"
                      f"enable='between(t,{c0:.3f},{c1:.3f})'")
            srt.append((t_video + c0, t_video + c1, txt))
        segf = os.path.join(tmp, f"segment_{seg}.mp4")
        # concat FILTER (not the concat demuxer): cards and clips have different time bases, and the demuxer dropped the 6 s title
        # card in segment 1 (seen 2 Dec); the filter re-times every piece
        ins = []
        for p in pieces:
            ins += ["-i", p]
        n = len(pieces)
        chain = "".join(f"[{i}:v]settb=1/{FPS},setpts=N/({FPS}*TB)[p{i}];" for i in range(n))
        chain += "".join(f"[p{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0,{','.join(vf)}[v];"
        chain += f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={dur:.3f}[a]"
        run(ins + ["-i", wav, "-filter_complex", chain, "-map", "[v]", "-map", "[a]", "-t", f"{dur:.3f}"] + encode_args(19) +
            ["-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", segf])
        seg_files.append(segf)
        edl_used["segments"].append({"segment": seg, "start_in_video_s": round(t_video, 3), "length_s": round(dur, 3),
                                     "narration_s": round(wav_seconds(wav), 3), "pictures_s": round(t, 3), "last_frame_held_s": round(hold, 3),
                                     "pieces": [list(p) for p in EDL[seg]]})
        t_video += dur

    # 3) the whole video: segments joined (same parameters, so no re-encode), MP4 with the index at the front
    lst = os.path.join(tmp, "all.txt")
    with open(lst, "w", encoding="utf-8") as f:
        f.writelines(f"file '{p.replace(chr(92), '/')}'\n" for p in seg_files)
    final = os.path.join(out, "intro_to_study.mp4")
    run(["-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", final])

    def ts(x):
        h, r = divmod(x, 3600); m, s = divmod(r, 60)
        return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s - int(s)) * 1000)):03d}"
    with open(os.path.join(kit, "captions.srt"), "w", encoding="utf-8") as f:
        for i, (c0, c1, txt) in enumerate(srt, 1):
            f.write(f"{i}\n{ts(c0)} --> {ts(c1)}\n{txt}\n\n")
    edl_used["total_s"] = round(t_video, 3)
    with open(os.path.join(kit, "edl.json"), "w", encoding="utf-8") as f:
        json.dump(edl_used, f, indent=1, ensure_ascii=False)
    print(f"{final}  {t_video:.1f} s")


if __name__ == "__main__":
    main()
