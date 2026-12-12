# Workflow Routing Playbooks

Use these five end-to-end playbooks when routing a user request in Auto Mode.

---

## Playbook A — Talking-Head Short from Scratch (45–60s)
1. **Clarify only missing essentials**: Target platform (Reels/TikTok/Shorts), core takeaway, and language (default to the user's prompt language).
2. **Generate 5 angles or go straight to script** using `vertical-scriptwriter`:
   - Deliver **teleprompter-ready spoken copy first** in 1–3 sentence breath blocks.
   - Build a **0–3s Triple Hook** (spoken hook + physical motion + 3–6 word on-screen text).
   - Run `estimate_pacing.py` (when terminal access is available) or verify target word count (~125–165 words for dynamic pacing).
3. **Add visual & safe-zone layer** using `procedural-video-director`:
   - Flag punch-zoom timestamps on key emphasis phrases.
   - Apply 9:16 safe-zone margins (`120px` top, `340px` bottom, `100px` right).
   - Provide optional AI B-roll prompts if supporting cutaways are needed.

---

## Playbook B — Long Video / Podcast to Viral Shorts
1. **Ingest transcript or timecoded notes** using `footage-curator`:
   - Score candidate segments from 0 to 100 (`references/viral-scoring-rubric.md`).
   - Return top 5–15 segments with exact `IN`/`OUT` timecodes, 0–3s hook rewrite if the original opening is slow, and suggested CTA.
2. **Adapt for vertical framing** using `procedural-video-director`:
   - Use `ffmpeg_toolkit.py reframe-vertical` (or equivalent FFmpeg filter) for 16:9 -> 9:16 conversion.
   - Use `ffmpeg_toolkit.py trim-silence` to tighten dead air (> 0.4–0.5s pauses).
   - Recommend dynamic captions inside the center safe zone and a `1.15x–1.25x` punch-zoom on the climax line.

---

## Playbook C — Raw Footage Cleanup & Edit Prep
1. **Log every take** (`footage-curator`):
   - Classify each take as `KEEP`, `CUT`, or `ALT` with start/end timecodes and delivery notes.
2. **Apply deterministic FFmpeg cleanup** (`procedural-video-director`):
   - Remove dead pauses (`silenceremove`).
   - Normalize loudness to `-16 LUFS` (`loudnorm=I=-16:TP=-1.5:LRA=11`).
   - Keep visual pattern interrupts every `<= 3.5s` using J-cuts, L-cuts, B-roll, or punch-zooms.

---

## Playbook D — Software / App Product Launch Demo
1. **Write tight voiceover** (`vertical-scriptwriter`):
   - Lead with the user pain or surprising result in 0–3s—never with "Welcome to our dashboard."
2. **Direct motion and UI framing** (`procedural-video-director`):
   - Specify 2.5D device mockups, cursor focus zooms, and deterministic Remotion (`useCurrentFrame`, `spring`, `interpolate`) or HTML/GSAP animation rules.
   - Enforce social safe-zones so UI tooltips and subtitles never sit under platform buttons.

---

## Playbook E — Cinematic AI Video B-Roll Sequence
1. **Deconstruct into 3-second beats** (Hook shot -> Context/Action shot -> Payoff shot).
2. **Author prompts** (`procedural-video-director` + `references/cinema-prompt-grammar.md`):
   - Lock lens focal length, camera movement, lighting setup, color grade, and frame cadence across shots so the edit cuts together coherently.
