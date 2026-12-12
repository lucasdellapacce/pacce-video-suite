#!/usr/bin/env python3
"""
Spoken Pacing and Duration Estimator for Vertical Video Scripts.

Reads a script from a local file path or standard input, removes bracketed
stage directions ([...]) and parenthetical notes ((...)), counts spoken words,
and estimates spoken duration across natural, dynamic, and fast-cut cadences.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

CADENCES_WPS = {
    "natural": 2.33,   # ~140 words per minute
    "dynamic": 2.83,   # ~170 words per minute
    "fast_cut": 3.40,  # ~204 words per minute
}


def strip_stage_directions(text: str) -> str:
    """Remove bracketed/parenthetical cues and non-word punctuation."""
    cleaned = re.sub(r"\[.*?\]", " ", text, flags=re.DOTALL)
    cleaned = re.sub(r"\(.*?\)", " ", cleaned, flags=re.DOTALL)
    cleaned = re.sub(r"[^\w\s]", " ", cleaned, flags=re.UNICODE)
    return " ".join(cleaned.split())


def estimate_duration(text: str) -> dict[str, float | int]:
    """Return word count and estimated durations in seconds."""
    spoken_text = strip_stage_directions(text)
    words = spoken_text.split()
    word_count = len(words)

    if word_count == 0:
        return {
            "word_count": 0,
            "natural_sec": 0.0,
            "dynamic_sec": 0.0,
            "fast_cut_sec": 0.0,
        }

    return {
        "word_count": word_count,
        "natural_sec": round(word_count / CADENCES_WPS["natural"], 1),
        "dynamic_sec": round(word_count / CADENCES_WPS["dynamic"], 1),
        "fast_cut_sec": round(word_count / CADENCES_WPS["fast_cut"], 1),
    }


def classify_window(dynamic_sec: float, min_sec: float, max_sec: float) -> tuple[str, str]:
    """Classify whether dynamic duration fits inside the target window."""
    if dynamic_sec == 0:
        return "empty", "No spoken words detected after stripping stage directions."
    if min_sec <= dynamic_sec <= max_sec:
        return "ideal", f"On target: dynamic pacing ({dynamic_sec:.1f}s) fits within {min_sec:.0f}-{max_sec:.0f}s."
    if dynamic_sec < min_sec:
        return "short", f"Short ({dynamic_sec:.1f}s < {min_sec:.0f}s): expand with one concrete example or proof point."
    if dynamic_sec <= max_sec + 15:
        excess_words = max(1, round((dynamic_sec - max_sec) * CADENCES_WPS["dynamic"]))
        return "slightly_long", (
            f"Slightly long ({dynamic_sec:.1f}s > {max_sec:.0f}s): trim roughly {excess_words} words."
        )
    return "too_long", (
        f"Too long ({dynamic_sec:.1f}s) for a single {max_sec:.0f}s short: tighten or split into 2 parts."
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Estimate spoken duration and pacing for short-form video scripts."
    )
    parser.add_argument(
        "script_path",
        nargs="?",
        help="Optional path to a UTF-8 script file. Reads from stdin when omitted.",
    )
    parser.add_argument(
        "--min-sec",
        type=float,
        default=40.0,
        help="Minimum target duration in seconds for dynamic pacing (default: 40).",
    )
    parser.add_argument(
        "--max-sec",
        type=float,
        default=60.0,
        help="Maximum target duration in seconds for dynamic pacing (default: 60).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output metrics and diagnosis as JSON.",
    )
    args = parser.parse_args()

    if args.script_path:
        path = Path(args.script_path)
        if not path.is_file():
            print(f"Error: file not found: {path}", file=sys.stderr)
            return 1
        content = path.read_text(encoding="utf-8")
    else:
        content = sys.stdin.read()

    metrics = estimate_duration(content)
    status, message = classify_window(float(metrics["dynamic_sec"]), args.min_sec, args.max_sec)
    payload = {**metrics, "target_min_sec": args.min_sec, "target_max_sec": args.max_sec, "status": status, "diagnosis": message}

    if args.json:
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return 0

    print("=" * 54)
    print("SPOKEN PACING DIAGNOSTIC")
    print("=" * 54)
    print(f"Spoken words           : {metrics['word_count']}")
    print(f"Natural (~140 WPM)     : {metrics['natural_sec']:.1f}s")
    print(f"Dynamic (~170 WPM)     : {metrics['dynamic_sec']:.1f}s")
    print(f"Fast-cut (~204 WPM)    : {metrics['fast_cut_sec']:.1f}s")
    print("-" * 54)
    print(f"[{status.upper()}] {message}")
    print("=" * 54)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
