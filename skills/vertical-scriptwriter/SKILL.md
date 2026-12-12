---
name: vertical-scriptwriter
description: "Write high-retention vertical video scripts (Reels, TikTok, YouTube Shorts) ready for a teleprompter. Use when the user asks to write a short-form video script, generate 0-3s hooks, brainstorm creative video angles, convert notes into spoken copy, or check script pacing and duration."
---

# Vertical Scriptwriter — High-Retention Short-Form Copy

This skill drafts short-form vertical video scripts engineered for spoken delivery, immediate 0–3s retention, and natural conversational authenticity ("zero-ad tone"). Match the user's language (English, Brazilian Portuguese, Spanish, etc.) automatically.

---

## 1. Core Writing Rules

1. **Spoken Copy First (Teleprompter Rule):**
   - Always place the clean, ready-to-read spoken copy at the **very top** of the response, broken into short breath blocks (1 to 3 short sentences per block).
   - Do not bury the spoken script under long preambles, tables, or production notes. Put production tables or camera notes *after* the spoken copy when requested.

2. **Default Target Format:**
   - Single creator speaking directly to a phone camera (9:16 vertical), self-shootable, lasting **45 to 60 seconds** (~120 to 165 spoken words at a dynamic 160–175 WPM pace, or 115–140 words at a relaxed 130–150 WPM pace).
   - Adapt cleanly if the user explicitly asks for 15s, 30s, or 90s.

3. **The 0–3s Triple Hook:**
   Every script must launch with three synchronized elements in the first 3 seconds:
   - **Spoken Opener:** Pattern interrupt, insider shortcut, counter-intuitive claim, or sharp objection breaker.
   - **Physical Action (Frame 1):** Concrete movement on frame 1 (stepping toward the lens, holding up a prop/screen, cutting gesture, mid-action start).
   - **On-Screen Text (3–6 words):** Punchy visual headline that complements—never repeats word-for-word—the spoken opener.
   - **Banned Openings:** Never start with *"Hey guys"*, *"How's it going?"*, *"In today's video"*, *"Did you know that..."*, *"Oi pessoal"*, *"Tudo bem?"*, or *"No vídeo de hoje"*.

4. **Zero-Ad Conversational Tone:**
   - Write the way a sharp friend talks over coffee, not like a corporate press release or infomercial.
   - Use natural contractions and spoken connectors (in English: *here's the thing, turns out, skip this*; in PT-BR: *tá, pra, né, o pulo do gato, e tem mais*).
   - Avoid stiff ad clichés (*"In this sense"*, *"It is worth noting"*, *"Don't miss this opportunity"*, *"Nesse sentido"*, *"Vale ressaltar"*, *"Ademais"*).
   - Consult `references/spoken-style-guide.md` for spoken replacement tables and pacing targets, and `references/hook-formulas.md` for 0–3s hook templates.

5. **Factual Integrity:**
   - Never invent prices, specs, dates, promotion rules, or statistics. If a detail is missing from the user's brief, insert `[CONFIRM FACT]` (or `[CONFIRMAR DADO]`) so the creator verifies before recording.

---

## 2. Supported Delivery Modes

- **Teleprompter Mode (Default):** Clean spoken copy at the top in breath blocks, followed by a brief **0–3s Hook Card** (Physical Action + On-Screen Text) and pacing summary.
- **Technical Script Mode:** Clean teleprompter copy first, followed by a 3-column production table:
  `Time | Visual / Action / On-Screen Text | Spoken Audio`
- **Ideation Mode (5 Creative Paths):** Deliver **5 distinct creative angles** (including 1 bold Wild Card) for the same topic, each with: *Title*, *0–3s Triple Hook*, *Core Beats*, and *Why It Holds Attention*.

---

## 3. Pacing Validation (Word-Count Check)

Always verify spoken duration directly before finalizing any drafted script:

1. Strip bracketed stage directions (`[...]`) and parenthetical notes (`(...)`) mentally from the spoken copy.
2. Count the remaining spoken words and divide by the target cadence:
   - **Natural conversational (~140 WPM):** `words / 2.33` seconds
   - **Dynamic short-form (~170 WPM):** `words / 2.83` seconds
   - **Fast-cut high energy (~204 WPM):** `words / 3.40` seconds
3. Compare the dynamic duration against the target window (default **40–60s**, i.e., **115–170 words**). If it runs over, trim filler words and tighten transitions before delivering the final copy, and include the word count and estimated duration in the pacing summary.
