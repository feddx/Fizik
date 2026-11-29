# ProfPixel Direction Rules (hook + camera)

Every new video's `script.md` MUST contain a **Hook** block and a **Camera Plan** table before any asset is generated.
Identity is fixed: Prof Pixel design, palette (`C` in `pp.js`), Fredoka type, dark starfield, one-word kinetic captions.

## 1. Hook (0–3 s)
- Frame 0 already has **motion on the subject**. No logo, no title card, no establishing shot.
- The first visual event, first VO word and first SFX land on the **same frame**.
- Show something surprising but **withhold the explanation** (freeze, "?", hidden value, impossible claim).
- Must read **with sound off**: one big on-screen question/claim, high contrast, single focal point.
- The hook's last frame must **physically continue** into scene 1 (same object, same space) via camera move, not a cut.
- Design it from the topic's own mechanic. Do not reuse the previous video's device (countdown, gauge, "guess") unless it is the best fit.
- Checklist: [ ] motion at f0 [ ] sync VO/SFX/visual [ ] info gap [ ] mute-readable [ ] continuous exit

## 2. Camera
Build each video as **one world** (`withCam` + `camAt` keyframes in `pp.js`), not as separate slides.
Every move needs a reason. Allowed moves and when to use them:

| Move | Use it to... |
|---|---|
| Dolly-in (`z` up) | point at the cause: pivot, force, number |
| Dolly-out (`z` down) | reveal context, scale, the payoff |
| Track / follow (`x`,`y` follow object) | keep a moving subject in frame (falls, launches) |
| Tilt / crane (`y` change) | follow vertical motion, reveal height |
| Pan (`x` change) | move between cause and effect in the same space |
| Controlled orbit (small `r` roll + parallax) | add depth on a held moment (freeze, reveal), max ~6° |
| Shake (`shake()`) | impacts only |

Transitions, in order of preference:
1. **Continuous move** through the same world (dolly/track/crane).
2. **Object transformation** (the object itself changes: table grows, coin becomes graph point).
3. **Match cut** (same shape/position, new context).
4. **Time manipulation** (freeze, slow-mo, rewind) with visible cue.
5. Crossfade only when nothing above fits.

Rules: keep screen direction consistent (gravity = down, time = left→right); no move while a number is being read; end on a wide shot for the payoff/CTA.

## 3. Camera Plan template (fill per scene)
| Time | Scene | Camera move | Why (what it explains) | Transition out |
|---|---|---|---|---|

## Cost note
All of this is code in `pp.js` and the video's `anim.html`: 0 generation credits. Render time grows slightly (larger world draws).
