#!/usr/bin/env python3
"""
Local FFmpeg & FFprobe Toolkit for Procedural Video Director.

Dependency-free Python 3 standard-library wrapper around locally installed
`ffmpeg` and `ffprobe` binaries. Operates strictly on local file paths supplied
by the user and never downloads packages or makes network requests.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path


def require_binary(name: str) -> str:
    """Return path to a required local binary or exit cleanly with guidance."""
    binary = shutil.which(name)
    if not binary:
        print(
            f"Error: '{name}' was not found on PATH. Install FFmpeg locally and try again.",
            file=sys.stderr,
        )
        raise SystemExit(2)
    return binary


def require_input_file(path_str: str) -> Path:
    """Validate that the input media file exists locally."""
    path = Path(path_str)
    if not path.is_file():
        print(f"Error: input file not found: {path}", file=sys.stderr)
        raise SystemExit(1)
    return path


def run_command(cmd: list[str]) -> int:
    """Execute a subprocess safely without shell interpolation."""
    print(f"[run] {' '.join(cmd)}")
    result = subprocess.run(cmd, shell=False, capture_output=True, text=True)
    if result.returncode != 0:
        if result.stderr:
            print(result.stderr.strip(), file=sys.stderr)
        return result.returncode
    if result.stdout:
        print(result.stdout.strip())
    return 0


def cmd_probe(args: argparse.Namespace) -> int:
    ffprobe = require_binary("ffprobe")
    input_path = require_input_file(args.input)
    cmd = [
        ffprobe,
        "-v",
        "quiet",
        "-print_format",
        "json",
        "-show_format",
        "-show_streams",
        str(input_path),
    ]
    result = subprocess.run(cmd, shell=False, capture_output=True, text=True)
    if result.returncode != 0:
        print(result.stderr.strip() or "ffprobe failed.", file=sys.stderr)
        return result.returncode

    data = json.loads(result.stdout or "{}")
    fmt = data.get("format", {})
    streams = data.get("streams", [])
    summary = {
        "file": str(input_path),
        "duration_sec": round(float(fmt.get("duration", 0) or 0), 2),
        "size_mb": round(int(fmt.get("size", 0) or 0) / (1024 * 1024), 2),
        "streams": [
            {
                "codec_type": s.get("codec_type"),
                "codec_name": s.get("codec_name"),
                "width": s.get("width"),
                "height": s.get("height"),
                "r_frame_rate": s.get("r_frame_rate"),
            }
            for s in streams
        ],
    }
    print(json.dumps(summary, indent=2))
    return 0


def cmd_extract_scenes(args: argparse.Namespace) -> int:
    ffmpeg = require_binary("ffmpeg")
    input_path = require_input_file(args.input)
    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    audio_out = out_dir / f"{input_path.stem}_audio.mp3"
    rc_audio = run_command(
        [ffmpeg, "-y", "-i", str(input_path), "-vn", "-acodec", "libmp3lame", "-q:a", "2", str(audio_out)]
    )
    if rc_audio != 0:
        return rc_audio

    scenes_log = (out_dir / "scenes.txt").as_posix()
    pattern = str(out_dir / "scene_%03d.jpg")
    select_filter = f"select='gt(scene,{args.threshold})',metadata=print:file='{scenes_log}'"
    return run_command(
        [ffmpeg, "-y", "-i", str(input_path), "-vf", select_filter, "-vsync", "vfr", pattern]
    )


def cmd_trim_silence(args: argparse.Namespace) -> int:
    ffmpeg = require_binary("ffmpeg")
    input_path = require_input_file(args.input)
    af_filter = (
        f"silenceremove=stop_periods=-1:stop_duration={args.duration}:stop_threshold={args.threshold}"
    )
    return run_command([ffmpeg, "-y", "-i", str(input_path), "-af", af_filter, str(args.output)])


def cmd_reframe_vertical(args: argparse.Namespace) -> int:
    ffmpeg = require_binary("ffmpeg")
    input_path = require_input_file(args.input)
    vf = (
        "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,boxblur=20:5[bg];"
        "[0:v]scale=1080:1920:force_original_aspect_ratio=decrease[fg];"
        "[bg][fg]overlay=(W-w)/2:(H-h)/2"
    )
    return run_command(
        [ffmpeg, "-y", "-i", str(input_path), "-vf", vf, "-c:a", "copy", str(args.output)]
    )


def cmd_punch_zoom(args: argparse.Namespace) -> int:
    ffmpeg = require_binary("ffmpeg")
    input_path = require_input_file(args.input)
    z = args.factor
    if z <= 1.0:
        print("Error: --factor must be greater than 1.0", file=sys.stderr)
        return 1
    vf = (
        f"crop='if(between(t,{args.start},{args.end}),iw/{z},iw)':"
        f"'if(between(t,{args.start},{args.end}),ih/{z},ih)':"
        f"(iw-ow)/2:(ih-oh)/2,scale=iw:ih"
    )
    return run_command(
        [ffmpeg, "-y", "-i", str(input_path), "-vf", vf, "-c:a", "copy", str(args.output)]
    )


def cmd_normalize_audio(args: argparse.Namespace) -> int:
    ffmpeg = require_binary("ffmpeg")
    input_path = require_input_file(args.input)
    af = f"loudnorm=I={args.lufs}:TP=-1.5:LRA=11"
    return run_command(
        [ffmpeg, "-y", "-i", str(input_path), "-af", af, "-c:v", "copy", str(args.output)]
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Local FFmpeg/FFprobe toolkit for Pacce Video Suite."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_probe = sub.add_parser("probe", help="Inspect video resolution, fps, and duration with ffprobe.")
    p_probe.add_argument("input", help="Path to local input video.")
    p_probe.set_defaults(func=cmd_probe)

    p_scenes = sub.add_parser("extract-scenes", help="Extract scene keyframes and MP3 audio.")
    p_scenes.add_argument("input", help="Path to local input video.")
    p_scenes.add_argument("output_dir", help="Directory to write keyframes and audio.")
    p_scenes.add_argument("--threshold", type=float, default=0.3, help="Scene change threshold (default: 0.3).")
    p_scenes.set_defaults(func=cmd_extract_scenes)

    p_trim = sub.add_parser("trim-silence", help="Remove silent pauses using FFmpeg silenceremove.")
    p_trim.add_argument("input", help="Path to local input video.")
    p_trim.add_argument("output", help="Path to output video.")
    p_trim.add_argument("--threshold", default="-30dB", help="Silence dB threshold (default: -30dB).")
    p_trim.add_argument("--duration", default="0.5", help="Minimum silence duration in seconds (default: 0.5).")
    p_trim.set_defaults(func=cmd_trim_silence)

    p_reframe = sub.add_parser("reframe-vertical", help="Convert 16:9 video to 1080x1920 9:16 with blurred background.")
    p_reframe.add_argument("input", help="Path to local input video.")
    p_reframe.add_argument("output", help="Path to output 9:16 video.")
    p_reframe.set_defaults(func=cmd_reframe_vertical)

    p_zoom = sub.add_parser("punch-zoom", help="Apply a timed center punch-zoom between start and end seconds.")
    p_zoom.add_argument("input", help="Path to local input video.")
    p_zoom.add_argument("output", help="Path to output video.")
    p_zoom.add_argument("--factor", type=float, default=1.2, help="Zoom factor > 1.0 (default: 1.2).")
    p_zoom.add_argument("--start", type=float, default=2.0, help="Zoom start time in seconds (default: 2.0).")
    p_zoom.add_argument("--end", type=float, default=5.0, help="Zoom end time in seconds (default: 5.0).")
    p_zoom.set_defaults(func=cmd_punch_zoom)

    p_norm = sub.add_parser("normalize-audio", help="Normalize audio loudness to EBU R128 (-16 LUFS).")
    p_norm.add_argument("input", help="Path to local input video.")
    p_norm.add_argument("output", help="Path to output video.")
    p_norm.add_argument("--lufs", type=float, default=-16.0, help="Target integrated LUFS (default: -16.0).")
    p_norm.set_defaults(func=cmd_normalize_audio)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
