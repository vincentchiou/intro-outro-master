#!/usr/bin/env python3
"""
Deterministic verification gate for intro-outro-master.
Checks resolution, yuv420p, mandatory 48000Hz stereo audio stream, duration bounds,
and optionally extracts preview frames for visual inspection.
"""
import argparse
import json
import os
import subprocess
import sys


def _parse_fps(rate_str: str | None) -> float:
    if not rate_str or "/" not in rate_str:
        return 0.0
    num, den = rate_str.split("/", 1)
    try:
        d = float(den)
        return float(num) / d if d > 0 else 0.0
    except ValueError:
        return 0.0


def verify_clip(
    video_path: str,
    min_dur: float,
    max_dur: float,
    preview_dir: str | None,
    tts_dur: float | None = None,
) -> list[str]:
    errors: list[str] = []
    if not os.path.exists(video_path):
        return [f"Clip not found: {video_path}"]

    cmd = [
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-show_entries", "stream=codec_type,codec_name,width,height,pix_fmt,r_frame_rate,sample_rate,channels",
        "-of", "json", video_path
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if res.returncode != 0:
        return [f"ffprobe failed: {res.stderr.strip()}"]

    data = json.loads(res.stdout)
    dur = float(data.get("format", {}).get("duration", 0))
    if dur < min_dur or dur > max_dur:
        errors.append(f"Duration {dur:.2f}s out of allowed range [{min_dur}s, {max_dur}s].")
    if tts_dur is not None and dur < tts_dur + 0.6:
        errors.append(f"Video duration {dur:.2f}s < tts_dur + 0.6s ({tts_dur + 0.6:.2f}s); voiceover would be truncated.")

    streams = data.get("streams", [])
    v_streams = [s for s in streams if s.get("codec_type") == "video"]
    a_streams = [s for s in streams if s.get("codec_type") == "audio"]

    if not v_streams:
        errors.append("Missing video stream.")
    else:
        vs = v_streams[0]
        w, h = vs.get("width"), vs.get("height")
        if (w, h) not in [(1920, 1080), (1080, 1920)]:
            errors.append(f"Resolution {w}x{h} is not 1920x1080 or 1080x1920.")
        if vs.get("pix_fmt") != "yuv420p":
            errors.append(f"pix_fmt is '{vs.get('pix_fmt')}', expected 'yuv420p'.")
        fps = _parse_fps(vs.get("r_frame_rate"))
        if fps < 24.0:
            errors.append(f"Video FPS is {fps:.2f}, expected >= 24fps.")

    if not a_streams:
        errors.append("Missing audio stream (must include 48000Hz stereo AAC even if silent).")
    else:
        aus = a_streams[0]
        if aus.get("codec_name") != "aac":
            errors.append(f"Audio codec is '{aus.get('codec_name')}', expected 'aac'.")
        if str(aus.get("sample_rate")) != "48000":
            errors.append(f"Audio sample_rate is '{aus.get('sample_rate')}', expected '48000'.")
        if int(aus.get("channels", 0)) != 2:
            errors.append(f"Audio channels is '{aus.get('channels')}', expected 2 (stereo).")

    if preview_dir and dur > 0.6 and not errors:
        os.makedirs(preview_dir, exist_ok=True)
        base = os.path.splitext(os.path.basename(video_path))[0]
        timestamps = [0.5, round(dur * 0.5, 2), max(0.1, round(dur - 0.3, 2))]
        for idx, ts in enumerate(timestamps, 1):
            out_png = os.path.join(preview_dir, f"{base}_frame{idx}_{ts}s.png")
            subprocess.run([
                "ffmpeg", "-y", "-ss", str(ts), "-i", video_path,
                "-frames:v", "1", out_png
            ], capture_output=True)

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify intro/outro clip compliance")
    parser.add_argument("video", help="Path to intro/outro/chapter MP4")
    parser.add_argument("--min-dur", type=float, default=1.5, help="Min duration in seconds")
    parser.add_argument("--max-dur", type=float, default=12.0, help="Max duration in seconds")
    parser.add_argument("--tts-dur", type=float, help="Optional TTS audio duration; enforces video >= tts_dur + 0.6s")
    parser.add_argument("--preview-dir", help="Optional directory to extract 3 preview PNGs")
    args = parser.parse_args()

    errors = verify_clip(args.video, args.min_dur, args.max_dur, args.preview_dir, tts_dur=args.tts_dur)
    if errors:
        print("VERIFICATION FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1

    print(f"VERIFICATION PASSED: {args.video} meets all intro-outro-master specs.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
