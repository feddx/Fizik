# Reference analysis: 7 videos Demir sent (2026-12-05)

## What they share
High-view videos never sell "physics". They take a moment the viewer has **lived**, describe it in **everyday words**, then reveal a hidden **system** behind it, as if it were technical. The viewer stays because it is *their* life being explained.

| Ref | Hook (first line) | Mechanism | Why it works | Visual technique |
|---|---|---|---|---|
| Apple 70° | "All the laptops in an Apple store used to be tilted on purpose." | hidden intent behind a familiar object | the viewer touched those laptops; "on purpose" = someone planned you | 3D store → paper case-file collage (map with dashed path "YOU", stamps "ON PURPOSE", "TOUCHED"), study cards with names/year |
| Foot + 6 | "Spin your right foot, draw a six, your foot flips." | **viewer test** (do it now) | the viewer becomes the experiment; proof in their own body | simple loop demo, then brain diagram |
| Car engine | "If you put a firecracker under a soup can…" | **build chain**: "but X, so you add Y. This is a Z." | each step opens the next problem = constant open loops | one low-poly garage, the machine grows part by part, camera never leaves |
| Airport swab | "They wipe a paper strip on your hands…" | lived ritual + "how can paper know?" | everyone did it and wondered | close-up objects, molecule race in a tube |
| Speed radar | "Does braking at the camera save you?" | **put "you" in a story** (night highway, 120, gas, brake) then the twist | the viewer's own trick gets debunked | first-person driving scene, two poles, timer |
| Tire hairs | "Why do new tires have little hairs?" | familiar oddity + myth ("not for grip") | everyone saw them | photoreal macro + a **3D mascot in the lower corner who acts**: shrugs on "grip", points at the dent, thumbs-up on "toothpaste", hand gestures timed to words |
| Self-checkout | "You dropped 3 T-shirts in the box, didn't scan, all appeared." | lived "how did it know?" | everyday mystery, ends with a home test (hold the tag to light) | crowded classroom analogy for chip collisions |

## Rules we take from this
1. **Topic filter (all 3 needed):** a moment a US adult has *personally lived* · a "how did it know / why does it do that" gap · a hidden system that can be shown in under 45 s. "Pure physics" (forces, waves, energy as a subject) is rejected.
2. **Language:** everyday words first, the technical name only after the viewer already understands ("This is a crankshaft").
3. **Hook types that worked here:** viewer test, "you" story, hidden intent ("on purpose"), lived oddity, myth flip. Score them with `.claude/skills/hook-craft`.
4. **Structure option, the build chain:** "but … so you … this is a …", one growing machine, one location.
5. **End with a home test or a "now you know" moment** when possible (checkout tag to light, left foot).
6. **Prof Pixel acts.** He reacts on cue: shrug at the myth, point at the cause, lean in at the twist, thumbs-up at the payoff, mouth moving with the VO. He stays in the lower area, out of the caption zone. This needs a small pose/rig system in `tools/pp.js` (0 credits). **Needs Demir's OK (format change).**
7. **Case-file collage look** (Apple ref) for "hidden intent" topics: paper cards, red stamps, dashed path. This is an optional second visual language.

## Topic + hook proposals (NOT produced; waiting for Demir)
Score = stop power / info gap / self-relevance / specificity / originality, 0–5 each, max 25.

### A. Gas pump clicks off by itself
1. "The gas pump knows your tank is full, but there's no sensor in it." (lived oddity + contradiction) **22**
2. "Hold the gas pump and listen: that click is a tiny hole running out of air." (specific reveal) 19
3. "Ever topped off after the click? Here's what you just did to your car." (loss) 20
Mechanism: the small hole near the nozzle tip pulls air (venturi). When fuel covers it, the vacuum trips a diaphragm and the latch snaps. Home test: next fill-up, look for the hole.

### B. Holding your car key to your chin
1. "Can't unlock your car from far away? Put the key under your chin." (**viewer test**) **23**
2. "Your head is an antenna. Your car key proves it." (curiosity) 20
3. "Car out of range? Everyone presses harder. The trick is your skull." (myth flip) 21
Mechanism: the water-filled head acts as a capacitor/antenna and boosts the signal. Verified in tests: range gains of a few car lengths. Flag: the claim must stay modest.

### C. The elevator "close door" button
1. "The close-door button in most US elevators does nothing. On purpose." (hidden intent, Apple-style) **23**
2. "You've pressed this button a thousand times. It was never connected to anything." (self-relevance) 22
3. "Why the elevator ignores you: a 1990 law." (specific) 18
Mechanism: under the ADA, doors must stay open long enough; many close buttons work only in firefighter mode. Flag: "most" needs a source check; may need to say "many".

### D. Store security gate beeps when you paid
1. "You paid. The gate still beeped. Here's what the cashier forgot." (lived + "you" story) **22**
2. "Those two pillars at the store exit are listening for one sound." (curiosity) 20
3. "Ever beeped at a store exit? It might be your own shoes." (surprise; true: tags sewn in at the factory) 21
Mechanism: an acoustomagnetic tag rings at 58 kHz. Deactivation fails, or the tag came in on an item from another store.

### E. Your microwave messes up Wi-Fi
1. "Your Wi-Fi drops every time someone makes popcorn. It's not a coincidence." (lived) 21
2. "Your microwave and your router scream on the same channel." (analogy) 19
3. "Try it: start a video call, then start the microwave." (**viewer test**) **22**
Mechanism: both use 2.4 GHz, and the shielding leaks a little. 5 GHz Wi-Fi fixes it.

Recommendation: **B, C and A** first (two of them have a viewer test or hidden intent, the strongest types in the refs).
