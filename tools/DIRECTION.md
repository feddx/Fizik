# ProfPixel Direction Rules (hook + camera)

Every new video's `script.md` MUST contain a **Hook** block and a **Camera Plan** table before any asset is generated.
Identity is fixed: Prof Pixel design, palette (`C` in `pp.js`), Fredoka type, dark starfield, one-word kinetic captions.

## 1. Hook (0–3 s)
Hook writing and scoring: .claude/skills/hook-craft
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

## 4. Script formula (mandatory for every new video, adopted 2026-12-01)
Hook → Promise → Value 1 → Open loop 1 → Value 2 → Open loop 2 → Final value (payoff) → CTA
Timing for ~45 s, at ~2.6 words/s:

| Beat | Time | Job | Example (coffee) |
|---|---|---|---|
| Hook | 0–3 s | stop the scroll (see §1) | "Why does your coffee only spill when you're in a hurry?" |
| Promise | 3–6 s | say exactly what they'll get | "In 40 seconds you'll know why, and the one trick that stops it." |
| Value 1 | 6–15 s | first real insight | resonance: coffee sloshes like a swing |
| Open loop 1 | ~15 s | reason to stay | "But that's not even the weird part." |
| Value 2 | 15–28 s | deeper insight / twist | your steps push it in sync, so the wave grows |
| Open loop 2 | ~28 s | second reason to stay | "And this is where most people get it wrong." |
| Final value | 28–38 s | payoff + practical fix | start slow, no sudden moves, eyes on the cup |
| CTA | 38–45 s | one specific action | "Comment how many you spilled this week. Part 2 tomorrow." |

Rules:
- The promise must be concrete (a number of seconds, a trick, an answer). Never "stay till the end".
- Open loops must be true and paid off right after. No fake cliffhangers.
- Each loop sits just before a natural drop-off point, so after the first explanation is "complete".
- One CTA only. Prefer comment prompts tied to the content, or "follow for part 2" when a sequel exists. No DM-bait without a real DM deliverable.
- On screen: show the beat as a small tag (e.g. "THE TWIST", "THE FIX") so the structure is visible on mute.
- Captions: emphasis words big, connective words small (mixed-size kinetic), at y=1300 (`CAP_Y` in pp.js; IG safe zone, Demir OK 12-05; was 1500) with a dark outline so they read over Prof.

## 5. X-ray / instrument language (from the "9G" reference, 2026-12-02)
Use when the physics acts on a body or an object's insides. Keep the premium palette (black / white light / orange; red only for "danger" body parts).
- `perspGrid()`: 3/4 perspective floor for depth.
- `xraySeated()`: translucent "you" body, bones as lines; parts under load glow red/orange (`hot`: spine, neck, head, legs, arms).
- `chevrons(x, y, n, angle)`: stacked force arrows. **n = magnitude**, so the count must scale with the real value.
- `gauge2(label, value, unit, frac, status)`: instrument panel with segmented bar + body icon tinted by status.
- `callout(label, px, py, tx, ty)`: leader-line tag pointing at a part.
- `captionChunk()`: 3–4-word karaoke box, active word orange (an alternative to kineticLow; use one per video).
Narrative devices to include:
- **"Imagine you're …"**: put the viewer in the scene right after the promise.
- **Everyday comparison twist**: scale the number against something the viewer has felt (roller coaster, braking hard, elevator).
- **Share CTA**: "Send this to the friend who …" (DM shares are the strongest IG signal). It can be paired with one comment question.
