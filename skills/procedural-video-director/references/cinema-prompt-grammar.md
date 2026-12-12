# Cinematic AI Video Prompt Grammar

Use this standardized visual grammar when writing prompts for AI video generation models (**Google Veo**, **Kling**, **ByteDance Seedance**) so multi-shot edits share consistent optics, lighting, and motion cadence.

---

## 1. Five-Part Prompt Structure

1. **Shot Type & Subject Action:** Framing size + clear, single physical verb happening in real time.
2. **Lens & Depth of Field:**
   - `35mm anamorphic lens, f/1.8` (cinematic wide environment with gentle horizontal flares)
   - `50mm prime, f/1.4` (natural human perspective, shallow background bokeh)
   - `85mm portrait lens, f/2.0` (tight subject isolation, compressed background)
   - `24mm wide-angle` (dynamic handheld or architecture scale)
3. **Camera Movement (Pick ONE primary move per 3–5s shot):**
   - `slow push-in` (builds focus and tension)
   - `orbital tracking shot` (premium product or hero reveal)
   - `smooth pedestal up` (environment reveal)
   - `gentle handheld micro-shake` (documentary/authentic creator feel)
   - `static locked tripod` (clean background for overlaid motion graphics)
4. **Lighting & Atmosphere:**
   - `soft key light with subtle rim light`, `volumetric god rays`, `golden hour window light`, `moody chiaroscuro`, `clean studio softbox`.
5. **Color Grade & Motion Cadence:**
   - `Kodak Vision3 500T film texture, subtle 35mm grain, natural skin tones, 24fps cinematic motion cadence`.

---

## 2. Model-Specific Formatting Templates

### Google Veo
> Focus on temporal stability, natural physics, and clear spatial transitions.

```text
High-fidelity cinematic 4K shot. [Subject and single clear action]. Shot on 35mm anamorphic lens, f/1.8, [camera movement], shallow depth of field. [Lighting setup], realistic surface textures, soft natural shadows. Graded like Kodak Vision3 500T, subtle film grain, 24fps temporal stability.
```

### Kling
> Pair crisp optical parameters with motion intensity and negative constraints.

```text
Cinematic 4K video, [Subject and single clear action], 50mm f/1.4 lens, [camera movement], [lighting setup], photorealistic textures, natural motion physics. --motion 5 --cfg 0.6 --negative blurry, distorted anatomy, jitter, text artifacts
```

### ByteDance Seedance
> Emphasize organic human gesture, posture continuity, and camera trajectory.

```text
[Subject and natural human action], [camera movement] on 35mm lens, shallow depth of field, [lighting setup], realistic cloth and skin dynamics, smooth continuous motion, natural film color grade.
```
