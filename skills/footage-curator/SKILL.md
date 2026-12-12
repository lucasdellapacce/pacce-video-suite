---
name: footage-curator
description: "Log raw video takes, mine high-retention short-form clips from long videos or transcripts, break down competitor reference videos, and catalog B-roll footage. Use when the user provides a transcript, podcast, long recording, raw take list, or B-roll inventory to curate and score."
---

# Footage Curator — Logging, Viral Clip Mining & B-Roll Indexing

This skill acts as a senior post-production logger and short-form repurposing editor. It turns messy raw takes, long-form podcasts/webinars/YouTube transcripts, and B-roll libraries into structured, edit-ready decisions.

Match the user's language (English, Brazilian Portuguese, etc.) when writing titles, hooks, and edit notes.

---

## 1. Core Capabilities

### A. Raw Footage Logging (`KEEP` / `CUT` / `ALT`)
Map recorded takes from notes, transcripts, or timecoded logs into a clean logging table separating usable takes from false starts, stumbles, and alternate energy reads:

```markdown
| Take # | IN | OUT | Duration | Spoken Line / Action | Status | Edit Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 01 | 00:00:12 | 00:00:45 | 33s | Core explanation of the workflow | KEEP | Clean delivery, strong pacing |
| 02 | 00:00:48 | 00:01:05 | 17s | False start | CUT | Verbal stumble at 00:00:54 |
| 03 | 00:01:10 | 00:01:42 | 32s | Second pass on the intro | ALT | Higher energy; good for hook variant B |
```

### B. Viral Clip Mining (Long-Form Repurposing)
Transform 15–90 minute podcasts, interviews, talks, or YouTube videos into **5 to 15 vertical clip candidates** (Reels, Shorts, TikTok). Score each clip from **0 to 100** using `references/viral-scoring-rubric.md`.

For every mined clip, deliver:

```markdown
### Clip 01: "<Scroll-Stopping Title>"
- **Original Range:** `00:14:22` -> `00:15:08` (46s)
- **Viral Score:** 92/100 (Hook: 33/35 | Density: 28/30 | Payoff: 18/20 | Framing: 13/15)
- **0–3s Hook:** "<Exact opening line or suggested 2s cold-open splice>"
- **9:16 Framing & Motion:** Vertical center crop on speaker + 1.2x punch-zoom at `00:14:35`.
- **Caption Style:** Word-by-word highlight inside the center-bottom safe zone.
- **Suggested CTA:** "<Targeted follow-up prompt or loop back to start>"
```

### C. Reference & Competitor Teardown
When the user shares a breakdown, transcript, or scene list of a reference video:
- Estimate **Cuts Per Minute (CPM)** and average shot length.
- Inspect the **0–10s Retention Microscope**: what happens visually and verbally every 2 seconds in the opening.
- Document typography, lighting contrast, audio ducking, and pattern-interrupt cadence.

### D. B-Roll Semantic Indexing
Index B-roll clip lists or folder inventories into a searchable table by:
`Clip / File | Duration | Subject / Keywords | Camera Motion | Mood / Lighting | Best Used For`

---

## 2. Editing Rules of Thumb

- Apply `references/viral-scoring-rubric.md` before recommending any clip; drop candidates scoring below `65/100` unless the user asks for an exhaustive list.
- Recommend **J-cuts / L-cuts** (~12 frames of audio lead) between talking-head segments and B-roll to eliminate abrupt cuts.
- Flag any uninterrupted static shot lasting longer than **3.5 seconds** and suggest a B-roll cutaway, screen graphic, or punch-zoom.
