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

For local editing without external APIs or cloud uploads, provide exact, self-contained FFmpeg/FFprobe commands the user can run on their own machine:

- **Inspect media metadata (resolution, fps, duration):**
  ```bash
  ffprobe -v quiet -print_format json -show_format -show_streams input.mp4
  ```
- **Extract audio + scene-change keyframes (0–10s hook inspection):**
  ```bash
  ffmpeg -y -i input.mp4 -vn -acodec libmp3lame -q:a 2 audio.mp3
  ffmpeg -y -i input.mp4 -vf "select='gt(scene,0.3)',metadata=print:file=scenes.txt" -vsync vfr scene_%03d.jpg
  ```
- **Trim dead air and silent pauses:**
  ```bash
  ffmpeg -y -i input.mp4 -af "silenceremove=stop_periods=-1:stop_duration=0.5:stop_threshold=-30dB" trimmed.mp4
  ```
- **Reframe horizontal 16:9 to vertical 9:16 (1080x1920) with blurred background fill:**
  ```bash
  ffmpeg -y -i input.mp4 -vf "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,boxblur=20:5[bg];[0:v]scale=1080:1920:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2" -c:a copy vertical.mp4
  ```
- **Timed center punch-zoom (e.g., `1.2x` from `2.0s` to `5.0s`):**
  ```bash
  ffmpeg -y -i input.mp4 -vf "crop='if(between(t,2.0,5.0),iw/1.2,iw)':'if(between(t,2.0,5.0),ih/1.2,ih)':(iw-ow)/2:(ih-oh)/2,scale=iw:ih" -c:a copy zoomed.mp4
  ```
- **Normalize audio loudness to EBU R128 (`-16 LUFS`):**
  ```bash
  ffmpeg -y -i input.mp4 -af "loudnorm=I=-16:TP=-1.5:LRA=11" -c:v copy normalized.mp4
  ```
