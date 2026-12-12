---
name: procedural-video-director
description: "Direct short-form visual pacing, deterministic programmatic motion (Remotion, HTML/GSAP, Three.js), social UI safe-zones, cinematic AI video prompts (Veo, Kling, Seedance), and local FFmpeg post-production. Use when the user needs visual direction, safe-zone specs, Remotion/motion rules, AI video prompts, or FFmpeg editing commands."
---

# Procedural Video Director — Motion, Prompts & Local FFmpeg

This skill handles the visual execution layer of video production: 3-act micro-viral pacing, deterministic programmatic animation, platform safe-zone layout, standardized cinema prompt engineering, and local FFmpeg processing.

---

## 1. 3-Act Micro-Viral Direction (15–60s)

1. **Act 1 — Visual Pattern Interrupt (0.0s – 2.5s):**
   - Immediate camera movement, kinetic scale spring (`damping: 12, mass: 0.5`), or foreground action in frame 1.
   - Establish contrast and focal point inside the first 300ms.
2. **Act 2 — Escalating Pacing (2.5s – 80%):**
   - Never leave a frame visually static for more than **2.2–3.5 seconds** (alternate punch-zooms, B-roll, UI callouts, or kinetic text).
   - Keep captions and motion elements strictly inside platform safe zones (`references/social-safe-zones.md`).
3. **Act 3 — High-Impact Resolution or Seamless Loop (Final 15–20%):**
   - Land the visual payoff or engineer a loop whose final sentence/motion connects seamlessly back to second 0.

---

## 2. Programmatic Video Rules (Remotion / HTML+GSAP / Three.js)

When generating code for programmatic video:
- **Strict frame determinism:** Drive every animation from `useCurrentFrame()` and `useVideoConfig()` (in Remotion) or explicit frame-stepped timelines (in GSAP/Canvas). Never rely on `setTimeout`, `requestAnimationFrame` drift, or non-deterministic async state during render frames.
- **Natural physics:** Prefer `spring()` and clamped `interpolate(..., { extrapolateLeft: "clamp", extrapolateRight: "clamp" })` over linear motion.
- **Beat-locked cuts:** When an audio beat map or BPM is provided, snap scene transitions and subtle scale pulses (`1.12 -> 1.0` over 4–6 frames) onto beat frames.
- **2.5D Device Mockups:** Use subtle perspective tilt and soft elevation shadows (`drop-shadow(0 25px 50px rgba(0, 0, 0, 0.25))`), zooming onto the active UI target rather than showing tiny full-screen recordings.
- **Safe-Zone Compliance:** Always consult `references/social-safe-zones.md` before placing titles, lower-thirds, or captions.

---

## 3. Cinematic AI Video Prompting

When writing prompts for AI video generators (**Google Veo**, **Kling**, **ByteDance Seedance**), structure every prompt with:
`[Subject & Action] + [Lens & Framing] + [Camera Motion] + [Lighting] + [Color Grade & Cadence]`

Read `references/cinema-prompt-grammar.md` for standardized lenses, camera moves, lighting keywords, and model-specific formatting.

---

## 4. Local FFmpeg Post-Production

For local editing without external APIs or cloud uploads, provide exact FFmpeg commands or (in terminal-capable environments with `ffmpeg` installed) run the bundled standard-library helper:

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/ffmpeg_toolkit.py --help
```

Supported subcommands (all operate strictly on local files you specify, and never download or install binaries):
- `probe` — inspect resolution, fps, duration, and audio streams via `ffprobe`.
- `extract-scenes` — extract scene-change keyframes (`scenes.txt` + `scene_XXX.jpg`) and `.mp3` audio for visual/hook inspection.
- `trim-silence` — remove dead air using FFmpeg `silenceremove`.
- `reframe-vertical` — convert 16:9 horizontal video to 1080x1920 9:16 with blurred background fill.
- `punch-zoom` — apply a timed `1.15x–1.25x` center zoom over an emphasis window.
- `normalize-audio` — apply EBU R128 loudness normalization (`I=-16:TP=-1.5:LRA=11`).

If `ffmpeg` is not installed on the user's machine, the script prints a clear message and exits cleanly without modifying anything; fall back to copy-paste FFmpeg commands the user can run once installed.
