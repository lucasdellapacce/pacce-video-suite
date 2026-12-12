---
name: video-production-hub
description: "Central creator video production hub and workflow router. Use when the user asks for an end-to-end video production plan, wants to choose a workflow across scripting, footage curation, viral clip mining, AI video prompting, programmatic motion graphics, or local FFmpeg editing, or provides raw media or an idea without specifying which step comes first."
---

# Video Production Hub

This skill acts as the central production coordinator for the **Pacce Video Suite**. It diagnoses what assets or goals the user has and routes the work through the right sequence of skills—whether starting from a blank topic, a raw recording, a long-form podcast transcript, a software demo, or a motion-graphics brief.

Respond in the language the user is using (for example, English or Brazilian Portuguese).

---

## 1. Auto-Routing Mode (Default)

When the user supplies a goal, file, transcript, or topic without picking a specific module, classify the input immediately and propose/execute the optimal chain:

| User Input | Route & Skill Sequence |
| :--- | :--- |
| **Raw footage file or folder** (`.mp4`, `.mov`, `.mkv`, take notes) | 1. `footage-curator` (Raw Footage Log: `KEEP` / `CUT` / `ALT`) -> 2. `procedural-video-director` (FFmpeg silence removal, punch-zooms, 9:16 reframe, EBU R128 loudness) |
| **Long video, podcast, or transcript** (15–90 min) | 1. `footage-curator` (Viral Clip Mining with 0–100 score + 0–3s hooks) -> 2. `vertical-scriptwriter` (tighten hook/CTA if re-recording) -> 3. `procedural-video-director` (9:16 reframe + captions + safe zones) |
| **Topic, idea, or product brief from scratch** | 1. `vertical-scriptwriter` (5 creative angles or teleprompter-ready script + pacing check) -> 2. `procedural-video-director` (3-act visual plan, B-roll prompts, safe zones) |
| **App, website, or software demo** | 1. `vertical-scriptwriter` (concise demo voiceover) -> 2. `procedural-video-director` (2.5D mockups, Remotion/GSAP motion rules, punch-zooms on UI) |
| **AI generative B-roll or cinematic shots** | `procedural-video-director` (standardized lens, lighting, motion grammar for Veo, Kling, or Seedance) |

For detailed step-by-step playbooks for each route, read `references/workflow-routing.md`.

---

## 2. Production Menu (By Phase)

When the user asks what this suite can do or requests a structured menu, present these capabilities clearly:

### Phase 1 — Strategy, Hooks & Scripting (`vertical-scriptwriter`)
1. **0–3s Triple Hook Lab**: Spoken opener + frame-1 physical action + 3–6 word on-screen text (no cliché intros).
2. **Teleprompter-First Short Script**: 45–60s conversational spoken copy in short breath blocks, free of ad-speak.
3. **5 Creative Angles Ideation**: 5 distinct concepts (including 1 bold Wild Card) with retention rationale.
4. **Spoken Pacing Check**: Word-count and spoken-duration diagnostic across natural, dynamic, and fast-cut cadences.

### Phase 2 — Curating & Repurposing (`footage-curator`)
5. **Raw Footage Logging**: Take-by-take `KEEP` / `CUT` / `ALT` timecode tables.
6. **Viral Clip Mining**: Extract 5–15 short-form clips from long transcripts or podcasts with 0–100 viral scores.
7. **Reference / Competitor Teardown**: Break down cuts per minute (CPM), 0–10s retention mechanics, lighting, and typography.
8. **B-Roll Semantic Indexing**: Searchable catalog of supporting clips by mood, topic, and camera motion.

### Phase 3 — Direction, Motion & Local Post-Production (`procedural-video-director`)
9. **3-Act Micro-Viral Direction**: 15–60s visual pacing (visual change every <= 2.5s, beat-sync, seamless loop).
10. **Programmatic Motion (Remotion / GSAP / Three.js)**: Deterministic frame-based rules, 2.5D device mockups, and social safe-zones.
11. **Cinematic AI Video Prompting**: Lens, camera motion, lighting, and color-grade prompts for Veo, Kling, and Seedance.
12. **Local FFmpeg Post-Production**: Lossless cuts, silence removal, EBU R128 audio normalization, 16:9-to-9:16 blur reframe, and punch-zooms.

---

## 3. Execution Rules

1. **Inspect media first when available:** If the user provides a local video file path in a terminal-capable environment (such as Claude Code or local Cowork) and `ffprobe` is available, inspect duration and resolution before prescribing edits.
2. **Chain steps without friction:** When the goal is a finished video plan, move smoothly from strategy/script to visual direction and post-production commands without forcing repetitive confirmations between obvious stages.
3. **Respect surface capabilities:** In chat environments without local shell access, deliver complete, ready-to-use tables, scripts, prompts, and copy-paste FFmpeg/Remotion snippets. In terminal-capable sessions, run the included Python 3 standard-library helpers when helpful.
