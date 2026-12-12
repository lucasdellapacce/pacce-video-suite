# Social Video Safe Zones & Layout Specs

Platform UI overlays (search bars, captions, profile avatars, and engagement buttons) cover significant portions of vertical and horizontal video frames. Keep all critical text, faces, and UI callouts inside the safe zone.

---

## 1. Vertical 9:16 (Reels, TikTok, YouTube Shorts — `1080 x 1920`)

| Margin | Reserved Pixels | Percentage | What Platform UI Sits Here |
| :--- | :--- | :--- | :--- |
| **Top** | `120 px` (use `180 px` for TikTok search overlap) | ~6–9% | Status bar, Following/For You tabs, search icon |
| **Bottom** | `340 px` (up to `420 px` with multi-line captions) | ~18–22% | Username, post description, audio ticker, CTA bar |
| **Right** | `100 px` (use `140 px` in lower half) | ~9–13% | Like, comment, bookmark, share, and audio disc buttons |
| **Left** | `60 px` | ~5.5% | Edge breathing room and curved-screen safety |

**Safe Core Canvas (`1080 x 1920`):**
- Horizontal safe span: `x = 60` to `x = 940` (`width = 880 px`)
- Vertical safe span: `y = 180` to `y = 1500` (`height = 1320 px`)
- **Ideal Subtitle / Caption Zone:** `y = 1180` to `y = 1440` (above the bottom description block, below the speaker's mouth/chin).
- **Ideal Top Headline / Hook Banner:** `y = 200` to `y = 360`.

---

## 2. Horizontal 16:9 (YouTube / Desktop — `1920 x 1080`)

| Margin | Reserved Pixels | What Platform UI Sits Here |
| :--- | :--- | :--- |
| **Top & Sides** | `80 px` | Title overlay on hover, channel watermark |
| **Bottom** | `120 px` | Scrubber timeline, play/pause, chapters, CC & fullscreen buttons |

**Safe Core Canvas (`1920 x 1080`):**
- `x = 80` to `x = 1840` (`1760 px`)
- `y = 80` to `y = 960` (`880 px`)

---

## 3. Subtitle & Typography Contrast Rules

- **Max 2 lines per subtitle card** (2–5 words per line for high-tempo vertical pacing).
- **Readability on bright footage:** Always pair bold sans-serif text (`#FFFFFF` or `#FFE600`) with a dark stroke (`2–4px` `#000000`) or soft dark pill backdrop (`rgba(8, 10, 16, 0.72)`).
- **Never cover the speaker's eyes or mouth:** Anchor captions at the lower third of the safe core (`y = 1220–1420` on 1080x1920), never dead center over the face.
