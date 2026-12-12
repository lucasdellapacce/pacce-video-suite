# Pacce Video Suite

An end-to-end creator video production suite for Claude across **claude.ai**, **Cowork**, and **Claude Code**. It covers the complete vertical and long-form workflow: production routing, high-retention scripting ready for a teleprompter, raw footage logging, viral clip mining, social safe-zones, programmatic motion rules, cinematic AI video prompting, and local FFmpeg post-production.

Works seamlessly in **English**, **Portuguese (PT-BR)**, and other languages—matching whatever language you write or record in.

## Included Skills

- **`video-production-hub`**: Central production router that inspects what you have (raw footage, a long video or transcript, an idea from scratch, a software demo, or a motion-graphics brief) and builds an end-to-end execution plan across the suite.
- **`vertical-scriptwriter`**: High-retention short-form scriptwriter (Reels, TikTok, YouTube Shorts) built around a *Spoken Copy First* workflow, 0–3s triple hooks (spoken line + physical action + on-screen text), natural conversational pacing, and teleprompter-ready breath blocks.
- **`footage-curator`**: Post-production logger and viral clip miner. Turns raw takes into structured `KEEP` / `CUT` / `ALT` logging tables, scores long-form transcripts from 0 to 100 for short-form repurposing, breaks down reference videos, and indexes B-roll clips.
- **`procedural-video-director`**: Technical director for 3-act micro-viral pacing, deterministic programmatic video (Remotion, HTML/GSAP, Three.js), social UI safe-zones (9:16 and 16:9), standardized cinema prompt grammar (Veo, Kling, Seedance), and local FFmpeg commands.

## Included Commands

- `/pacce-video-suite:video-plan` — Route a video topic, raw file, or transcript into a complete production plan.
- `/pacce-video-suite:script` — Draft a teleprompter-ready vertical script with triple hooks and pacing check.
- `/pacce-video-suite:curate` — Log raw footage takes or mine scored viral clips from a long video or transcript.
- `/pacce-video-suite:hooks` — Generate 0–3s triple hooks and high-CTR title and thumbnail angles for any topic.

## How to Use

Simply describe what you are making in natural language or invoke one of the commands above:

- *"Turn this 40-minute podcast transcript into 8 viral Reels clips with scores and hooks."*
- *"Write a 50-second vertical script about automating morning routines, teleprompter first, in PT-BR."*
- *"Build a Remotion/FFmpeg workflow to reframe this 16:9 demo into 9:16 with safe zones."*
- *"Write a cinematic video prompt for Veo showing a slow push-in over a creator desk."*

## Included Local Scripts

This plugin includes two optional, dependency-free Python 3 standard-library scripts for environments with terminal access (Claude Code and local Cowork sessions):

1. `skills/vertical-scriptwriter/scripts/estimate_pacing.py`: Reads a script from a local file or standard input, strips bracketed/parenthetical stage directions, counts spoken words, and estimates spoken duration across natural, dynamic, and fast-cut cadences.
2. `skills/procedural-video-director/scripts/ffmpeg_toolkit.py`: Optional helper that checks whether `ffmpeg` and `ffprobe` are already installed on your machine and runs local media operations (`probe`, `extract-scenes`, `trim-silence`, `reframe-vertical`, `punch-zoom`, `normalize-audio`) on local video files you specify. It never downloads or installs binaries or packages.

## Data and Privacy

Pacce Video Suite contains only Markdown instructions, reference guides, and local Python 3 standard-library utilities. It makes **no network requests**, connects to **no external MCP servers or third-party APIs**, stores **no credentials**, and sends **no user data** outside your local Claude session.

## Local Testing & Validation

Test the plugin locally in Claude Code before or after installing:

```bash
claude --plugin-dir ./pacce-video-suite
claude plugin validate ./pacce-video-suite
```
