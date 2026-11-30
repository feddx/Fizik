# Prof Pixel: deep research for the next 3 videos

Date: 2026-11-30. Format reminder: 9:16, 40-48 s, one male English voice, one continuous camera world (see `tools/DIRECTION.md`: frame 0 already moving, VO/SFX/visual land on the same frame, hook's last frame physically continues into scene 1, mute-readable).

Legend: **[S]** = sourced and read this session. **[C]** = my own calculation (formula shown, inputs flagged). **[?]** = shaky or unverified, do not put in VO without a recheck.

Narration budget: about 2.6 words per second, so 45 s is roughly 115-125 words. No ellipses in any narration line below.

---

# 1. KETCHUP: nothing, then a flood

## 1A. Verified science

### Mechanism in plain words
1. Ketchup is tomato particles (plus fibre, thickeners, spices) dispersed in a liquid. The solids touch and form a continuous network, so at rest ketchup behaves like a soft solid. Sources: Univ. of Melbourne's Anthony Stickland quoted at https://www.futurity.org/ketchup-physics-rheology-1321922-2/ ; Netzsch application note ("solid-like structure, quantified with the yield stress") https://analyzing-testing.netzsch.com/en/application-literature/from-the-bottle-to-the-plate-flow-process-of-ketchup **[S]**
2. A **yield stress** is the minimum push needed before the network breaks and the material flows. Below it, ketchup only stretches elastically. Netzsch measured a viscosity peak at 15 Pa (AN355) and a yield point of 21.8 Pa (AN250), plate-plate rheometer, 25 C, one commercial ketchup: https://analyzing-testing.netzsch.com/en/application-literature/why-do-you-hit-the-end-of-your-ketchup-bottle-yield-stress-analysis **[S]**. A vane test on 20 supermarket ketchups at 23 C gave a **mean static yield stress of 45 Pa (range 25-65 Pa, SD 11)**: Panovska et al., Czech J. Food Sci. 27(3):165-170 (2009), https://cjfs.agriculturejournals.cz/pdfs/cjf/2009/03/04.pdf (DOI 10.17221/220/2008-CJFS) **[S]**. The same paper fits ketchup with the Herschel-Bulkley law tau = tau0 + K * (shear rate)^n, mean n = 0.68 (their range 0.2-1.6). **Say "roughly 20 to 50 pascals" in VO, never one number.**
3. Past the yield point it is **shear thinning**: the faster it is sheared, the lower its viscosity. Netzsch: for a 3 mm radius bottle neck at 5 ml/s the shear rate is 236 1/s and the viscosity is about 400 mPa s (0.4 Pa s); before flowing the viscosity was "nearly 800 Pa s" (AN250). https://analyzing-testing.netzsch.com/en/application-literature/from-the-bottle-to-the-plate-flow-process-of-ketchup **[S]**
4. That makes the "flood": slow flow thins the ketchup, thinner ketchup flows faster, faster flow thins it more. Stickland (Melbourne): "this sauce is shear thinning, so it flows more easily the greater the encouragement" https://www.futurity.org/ketchup-physics-rheology-1321922-2/ **[S]** (feedback-loop wording is my paraphrase of the same idea).
5. **Thixotropy**: the network rebuilds with time at rest. The Czech paper: ketchup "needs first to be shaken vigorously for a few seconds"; after strain stops, the stiffness moduli "after a few minutes" return to starting values (lab oscillation test, not a bottle) **[S]**. Netzsch AN355 describes a 3-step test for the rebuild time but gives no number in the text I could read **[S]**.

### Back-of-envelope numbers (animate these)
All **[C]** unless noted. Assumed ketchup density rho = 1100 kg/m^3 **[?]** (typical 1.1-1.2 g/cm^3, not sourced this session), g = 9.81.

| What | Formula | Result |
|---|---|---|
| Shear rate leaving a neck | 4Q / (pi R^3), Q = 5 ml/s, R = 3 mm | 236 1/s (matches Netzsch **[S]**) |
| Viscosity collapse | 800 Pa s / 0.4 Pa s | about 2,000x. **[?] Two different Netzsch tests/geometries**, so say "thousands of times", not "2,000" |
| Stress ketchup feels in a long neck from its own weight | tau_wall = rho g R / 2 | R = 3 mm: **16 Pa**; R = 5 mm: 27 Pa |
| Neck radius below which gravity alone cannot start flow | R_crit = 2 tau0 / (rho g) | tau0 = 15 Pa: 2.8 mm; 22 Pa: 4.1 mm; 45 Pa: 8.3 mm |
| Jolt needed to start flow in a 3 mm neck | a = 2 tau0 / (rho R) | tau0 22 Pa: 1.4 g; 45 Pa: 2.8 g. A hit or hard shake easily exceeds this |
| Thickness of a ketchup film that clings to a vertical wall | h = tau0 / (rho g) | 22 Pa: 2 mm; 45 Pa: 4 mm. Thinner films stay on the glass |
| Residue left after "emptying" a bottle | measured, 20 brands | mean 10 g, range 2.3-19 g **[S]** (Czech paper, Table 3) |
| Illustrative viscosity curve (not a measurement) | eta = tau0/rate + K rate^(n-1), tau0 = 22, n = 0.4, K = 8.1 chosen so eta(236) = 0.4 Pa s | 0.01/s: 2300 Pa s; 1/s: 30 Pa s; 10/s: 4.2; 100/s: 0.73; 236/s: 0.40 Pa s |

Simplifications to flag **[?]**: the wall-stress criterion treats the neck as a long tube open at both ends. A real inverted bottle also has to let air in (the "glug"), and a 15 cm ketchup column gives about 1.6 kPa of head, so air entry and the neck geometry matter too. Animate the criterion as "what the weight alone can do", not as a full bottle model. Label the curve "illustrative".

### Common wrong explanations
- "Ketchup is just very thick (like honey)." Honey is Newtonian: it flows at once and at a steady rate. Ketchup has a threshold, then thins.
- "Ketchup is a solid." Closer, but it is solid-like only below its yield stress. Stickland says "technically a solid"; Netzsch says "solid-like structure". Prefer "acts like a solid at rest".
- "A vacuum or air pressure holds it in." Air entry affects the glug, but it does not explain a yield threshold **[?]** (I found no source either way for the bottle case).
- "Hitting it makes it thicker." That is shear thickening (cornstarch and water). Ketchup does the opposite.
- Heinz marketing: "optimal flow speed 0.028 mph" repeats in press (Futurity page above). It is a company claim, not a measured property. **[?]** Avoid.

### What is still debated
- Whether a true yield stress exists at all. Barnes & Walters, "The yield stress myth?", Rheol. Acta 24 (1985) 323, https://www.doi.org/10.1007/BF01333960 ; Barnes, "The yield stress: a review or 'panta rhei'", J. Non-Newtonian Fluid Mech. 81 (1999) 133, https://www.doi.org/10.1016/S0377-0257(98)00094-9 (concludes it is useful as an engineering concept, not as an absolute). A later paper reports that the low-stress "viscosity" Barnes saw was a measurement artifact: https://link.springer.com/article/10.1007/s00397-017-0998-z **[S, abstract-level]**. For the video: "yield stress" is a practical threshold, and the number depends on the test (22 Pa vs 45 Pa above).
- Exact microstructure: which particle-particle forces hold the network. The vendor note offers only a layered-particle picture; I found no university source that nails the bonding. Say "tomato bits touch and jam", not a specific bond type.
- Recovery time is brand- and method-dependent.

## 1B. Hooks (first 3 s)

**Hook 1, myth bust**
- Line: "Ketchup isn't too thick. It's pretending to be a solid." (10 words)
- Frame 0: inverted bottle neck in close-up, a red dome of ketchup trembling in the opening, a plate with fries far below; a thumbnail-size "viscosity" meter on the counter reads a huge number and flickers. A finger flick makes the dome ripple but not fall.
- On-screen text: "THICK? NO." (kinetic, two words)
- Why it stops the scroll: attacks the viewer's own explanation for a lifelong annoyance.
- Score 7/10. Risk: "solid" is simplified; needs "acts like" in later beat.

**Hook 2, direct question (my pick)**
- Line: "Why does ketchup refuse, refuse, then flood your plate?" (9 words)
- Frame 0: same trembling dome at the bottle mouth, bottle tilting steadily (counter: angle 0 to 80 deg climbing), the dome does not move; on the last frame of the hook the dome slumps and a thick red tongue surges out. VO "refuse, refuse" is timed to two dome wobbles, "flood" to the surge.
- On-screen text: "NOTHING" then "FLOOD" (two kinetic words, swapped at 2.2 s)
- Why: it describes a shared, physical, slightly funny experience and promises the explanation. Information gap = the sudden switch, not the answer.
- Score 8.5/10. Risk: the pour itself reveals little but can feel like a generic food clip; the counter and the micro-zoom exit must say "physics" immediately.

**Hook 3, surprising claim**
- Line: "Hit a bottle of ketchup and it gets thousands of times thinner." (12 words)
- Frame 0: a log-scale viscosity bar fills the top third of the frame (full, red); a hand slaps the bottle from the side, the bar drops through six tick marks in 0.3 s.
- On-screen text: "1000x THINNER"
- Why: a big number plus an action, readable without sound.
- Score 7/10. Risk: the "thousands" rests on two different Netzsch tests **[?]**; the claim is "viscosity", not "thickness".

**Hook 4, visual-only twist**
- Line: "Solid or liquid? Same ketchup, both." (6 words)
- Frame 0: a tall ketchup tower stands in the shape of a cartoon spiral on the plate; a tap ripples through it, the top 20 percent sags into a puddle, then a tiny hand pokes it and the tower stands again. Loop-like, no explanation.
- On-screen text: "SOLID?" / "LIQUID?" alternating with each tap.
- Why: visually reads on mute; "same stuff, both states" is an odd claim.
- Score 7.5/10. Risk: no personal stake, so weaker for non-ketchup-pourers; less bottle-relatable.

**Recommended: Hook 2.** The viewer is the character; the gap (why a delay, then a surge) is exactly what the video resolves; the visuals (tilt, wobble, surge) are cheap shapes; the last frame is the bottle neck, which the camera can dolly into for the micro-zoom (continuous exit). Keep Hook 4's tower as the thixotropy beat (Beat 7).

## 1C. Beat sheet (about 45 s, about 122 words of VO)

Counter (top-left) shows live values throughout; named per beat.

| # | Time | Narration | Visual | Camera and purpose | Transition |
|---|---|---|---|---|---|
| 1 | 0-3 | "Why does ketchup refuse, refuse, then flood your plate?" | Hook 2: trembling dome, tilt counter, surge | Close on neck, slight track along the bottle; keeps subject big | Dolly **into** the ketchup in the neck (no cut) |
| 2 | 3-9 | "At rest, ketchup acts like a solid. Tomato bits touch and lock into a network." | Zoom through the red surface into a cross-section: round tomato particles jammed together, lines linking neighbours. Prof Pixel appears in the corner pointing. Counter: "STRESS 0 Pa" | Continuous microscopic zoom (shape-based); the cause is micro, so go micro | Pull back out along the same axis to the neck |
| 3 | 9-16 | "To break the network you need a push of roughly twenty to fifty pascals. Gravity in the neck falls short." | Stress gauge in the neck cross-section: needle at 16 Pa (gravity) against a banded zone 20-50 Pa "YIELD". Needle sticks. Counter: 16 Pa vs 20-50 Pa | Slow dolly-in on the gauge (point at cause), then hold, no move while numbers read | Hand/finger enters frame and pushes the needle (object continues) |
| 4 | 16-21 | "Now the strange part. Once it moves, it gets easier to move." (mid re-hook) | The push crosses the zone; particles snap apart; viscosity meter (log) plunges. Text "EASIER?" | Quick push-in with a small shake at the snap (impact), then dolly-out | The plummeting meter becomes the y-axis of a graph |
| 5 | 21-28 | "Moving breaks more links, so it thins. Thinner flows faster, and faster thins it more. That loop is your flood." | Meter transforms into the log viscosity-vs-shear-rate curve; a dot rides it down as the bottle tilts and the flow speeds up; circular arrow labelled flow, thin, faster. Counter: shear rate 0 to 236 1/s, viscosity 0.4 Pa s at the end | Crane down with the dot; tilt back to the bottle for the surge (payoff) | Surge fills the plate, camera moves wide |
| 6 | 28-34 | "A hard hit or a shake does the same job. It is a quick jolt that snaps the network." | Bottle jolted: stress pulse (acceleration counter, about 2 g) beats the yield band; particles pop | Orbit about 5 degrees on the held bottle (adds depth) | Plate tilts into a still dollop |
| 7 | 34-39 | "Leave it alone and the network slowly rebuilds, so a dollop stands up again." | Dollop re-grows its tower (Hook 4 asset): particles reconnect, counter "STRUCTURE 0 to 100 percent" over minutes (time-lapse, labelled) | Slow dolly-out to show plate and rest | Prof Pixel steps into frame holding the bottle |
| 8 | 39-45 | "So shake first, then tilt about forty-five degrees. Are you a tapper, a shaker, or a squeezer?" | Prof shakes the bottle, tilts 45 deg, even pour; three icons (hand, shake, squeeze) pop up as answer options | Wide end shot on Prof (character close for CTA) | End |

Practical tip support: shaking before use is stated in the Czech paper **[S]**; "about 45 degrees" is Stickland's pouring suggestion in Futurity **[S]**. The "tap on the 57" folklore is **not** supported by anything I found, so do not endorse it.

## 1D. Retention devices
- **Open loops:** (a) 0-3 s "then flood", closed at 21-28; (b) at 9 s "gravity falls short", closed at 16-21 when something does push it; (c) at 28 s "does the network ever come back?", closed at 34-39.
- **Re-hook at 16-21 s:** "Once it moves, it gets easier to move" is counter-intuitive (people expect more motion to need more effort).
- **Visual surprises:** the zoom into the tomato network at 3 s; the stress needle sticking just under the band; the viscosity bar crashing; the tower re-growing.
- **Instagram sticker:** poll on the end card "How do you free ketchup? Tap it / Shake it / Squeeze it / Knife". Optional quiz: "Ketchup gets thinner when you... (A) heat it up (B) shear it (C) stare at it": answer B, but only if the thermal part is not asserted (I did not verify the temperature effect).

## 1E. Accuracy guardrails (do NOT say)
- "Ketchup is a solid" without "at rest" or "acts like".
- "Ketchup gets thicker when hit" or any link to cornstarch (shear thickening is the opposite).
- A single yield stress as fact ("21.8 Pa", "45 Pa"). Say "roughly 20 to 50". Do not name Heinz or any brand for a number.
- "2,000 times thinner" as measured. Say "thousands of times".
- "A vacuum holds it" or "air pressure keeps it in".
- "Tap the 57" or "0.028 mph" as scientific facts.
- "It recovers in X minutes" with a figure; say "slowly".
- The 16 Pa gravity stress: keep it labelled "estimate for a straight neck" and do not claim it is the whole bottle story.
- Do not claim a temperature effect (cold fridge ketchup being worse) without checking. The Czech study measured at 23 C and 45 C but I did not extract the difference.

---

# 2. TEA LEAVES gather in the middle of a stirred cup

## 2A. Verified science

### Mechanism in plain words
1. Stirring makes the whole cup of tea circle. In the bulk, circling liquid needs a push toward the centre to curve its path (a centripetal force). That push comes from **pressure that is higher at the wall than at the centre**: dp/dr = rho * v^2 / r. That is the same pressure difference that makes the surface dip in the middle. Source: P. Rhines (Univ. of Washington) lab notes https://www.atmos.washington.edu/~dargan/509/lab5.pdf **[S]** ("a radial pressure gradient dp/dr ... 1/rho dp/dr = u^2/r").
2. Next to the cup floor, friction slows the tea, so it circles more slowly there and needs less inward push. **The pressure difference is still essentially the same** (it is set by the spinning tea above, and vertical velocity near a flat floor is tiny), so at the bottom the inward push is bigger than the circling needs. Rhines: this "pressure gradient pushes fluid and tea leaves toward the center in that boundary layer." **[S]**
3. Result: a donut-shaped overturning: inward along the floor, up in the middle, outward along the top, down the wall. Einstein's own wording (1926): friction means "the angular velocity ... and therefore the centrifugal force, will be smaller near the bottom than higher up ... the tea leaves are swept into the center by the circular movement" (translation quoted at https://searchanddiscovery.com/documents/Einstein/albert.htm , from Bowker 1988) **[S]**. Leaves are "rather heavier" than the tea, so they stay on the floor and are carried by the bottom flow (same quote) **[S]**.
4. The thin bottom layer is an **Ekman-type boundary layer**, about 1 mm thick in lab water: Heavers & Dapp, "The Ekman layer and why tea leaves go to the center of the cup", Phys. Teach. 48, 96 (2010), https://docs.rwu.edu/fcas_fp/858 **[S]**. Tandon & Marshall, "Einstein's Tea Leaves and Pressure Systems in the Atmosphere", Phys. Teach. 48, 292 (2010), https://dspace.mit.edu/handle/1721.1/118473 : same idea explains why low-pressure systems tend to bring storms and high-pressure systems fair weather **[S, abstract]**.
5. Same flow in a river bend sweeps sediment toward the inside of the bend (Einstein 1926, Naturwissenschaften 14, 223; DOI 10.1007/BF01510300; summary https://searchanddiscovery.com/documents/Einstein/albert.htm ) **[S]**.

### History (say it right)
- First correct explanation of the bottom-friction secondary flow: James Thomson, 1857; Boussinesq 1868 treated it theoretically; Einstein's 1926 paper made it famous: https://en.wikipedia.org/wiki/Tea_leaf_paradox (secondary, citing Bowker 1988, Einstein 1926, Thomson, Boussinesq) **[S, secondary]**. Einstein did not discover the flow; he applied it to river meanders. I did not read the Thomson primary text, so attribute as "Thomson in 1857, per standard histories".

### Back-of-envelope numbers
All **[C]**. Inputs: cup radius R = 4 cm, depth H = 5-8 cm, stirring 1 rev/s (Omega = 2 pi rad/s), water viscosity nu = 1.0e-6 m^2/s (20 C) or 0.47e-6 (60 C) or 0.36e-6 (80 C) (standard values, not sourced here).

| What | Formula | Result |
|---|---|---|
| Rim speed | Omega R | 25 cm/s at 1 rev/s; 50 cm/s at 2 rev/s |
| Surface dip, centre vs rim | h = Omega^2 R^2 / (2 g) | 3.2 mm at 1 rev/s; 12.9 mm at 2 rev/s |
| Pressure difference rim vs centre on the floor | delta p = rho g h = 0.5 rho Omega^2 R^2 | about 32 Pa at 1 rev/s |
| Ekman layer thickness | delta = sqrt(nu / Omega) | 0.40 mm (20 C), 0.27 mm (60 C), 0.24 mm (80 C) at 1 rev/s. Consistent in order of magnitude with the "about 1 mm" lab figure **[S]** |
| Spin-down time by Ekman pumping | T = H / (2 sqrt(nu Omega)) (two boundary layers, MIT 18.354 Ch. 22 https://ocw.mit.edu/courses/18-354j-nonlinear-dynamics-ii-continuum-systems-spring-2015/e643bddef224a1cf540f905c5ac8b7a4_MIT18_354JS15_Ch22.pdf **[S]** for the formula) | H = 5 cm: 10 s (20 C), 17 s (80 C). With a free surface and one rigid floor expect up to about 2x: **order 10-40 s [?]**. Verify by timing a real cup before putting a number in VO |
| Spin-down by viscosity alone | H^2 / nu | 2500 s (about 42 min) for H = 5 cm at 20 C |
| Speed-up from the secondary flow | ratio of the two | about 100-250x, i.e. why a stirred cup stops in seconds, not an hour **[C]**; qualitatively supported by Rhines ("spin-up time is much faster than the simple viscous diffusion time"). |

Good counters: "pressure difference rim to centre: 32 Pa", "surface dip 3.2 mm", "boundary layer 0.4 mm", "spin-down clock".

### Common wrong explanations
- "Centrifugal force throws things outward, so leaves should go to the rim." Right force, wrong place: it is the **imbalance** near the floor that matters (Einstein, Rhines above).
- "The leaves slide down the dip in the surface into the middle." The dip is the same pressure story, but the leaves sit on the floor and are moved by the **bottom flow**. Incomplete **[C]** (my judgment, no source calls it wrong).
- "Heavy leaves sink to the centre by gravity." They are heavy, which is why they stay on the floor, but gravity does not point them inward.
- "A whirlpool sucks them in." There is no suction; the inward motion is the bottom stream.
- "Coriolis force from Earth's rotation." Negligible in a cup. (The Ekman maths does use the rotating frame of the cup, which is why Coriolis shows up in some student pages. That is the cup's own rotation, not the Earth's.) Rhines: "Without needing to consider Coriolis forces." **[S]**
- "Einstein discovered it." See History.

### What is still debated
- Nothing about the basic mechanism: it is textbook. Details (turbulent stirring, exact time scales, precise radial speed) vary. Skip any detailed speed claim. One arXiv paper argues Einstein's own explanation differs slightly from the popular retelling (https://arxiv.org/pdf/2503.23847 **[?]**, not read in full). Avoid "Einstein explained it perfectly".
- Optional bonus, handle with care: the "teacup effect" is the mechanism in Luo and Hou's numerical evidence for a possible finite-time singularity of the Euler equations; this is numerical evidence, not a proof (Barkley, arXiv:1902.05993, https://arxiv.org/abs/1902.05993 **[S]**). Probably too much for 45 s.

## 2B. Hooks

**Hook 1, myth bust (my pick)**
- Line: "Stirring should fling tea leaves outward. They do the opposite." (9 words)
- Frame 0: top-down view of a swirling cup, 12 leaves orbiting; each leaf has a red dashed arrow pointing out ("expected"); the leaves spiral **in** against their arrows; a red "X" over the arrows.
- On-screen text: "OUT? NOPE."
- Why: contradicts what everyone feels about spinning things (carousel, car turns); visual contradiction is mute-readable.
- Score 8/10. Risk: viewers who know the effect see the answer; the gap must stay "why".

**Hook 2, direct question/challenge**
- Line: "Stir a cup of tea. Where do the leaves go?" (10 words)
- Frame 0: top-down swirl with three labelled zones (RIM / MIDDLE / EVERYWHERE) and leaves orbiting; a countdown pulse; at 2.5 s leaves converge (no explanation).
- On-screen text: "RIM? MIDDLE?"
- Why: a quiz in the first frame; invites a guess; fits an IG quiz sticker.
- Score 7/10. Risk: loose-leaf tea is less common than teabags; use "tea leaves or coffee grounds" in IG text.

**Hook 3, surprising claim**
- Line: "Einstein used tea leaves to explain why rivers bend." (9 words)
- Frame 0: top-down swirl where the spoon's circle morphs into an aerial river meander; leaves drift in both.
- On-screen text: "EINSTEIN + TEA = RIVERS"
- Why: famous name, odd pairing; true (Einstein 1926 paper opens with the teacup).
- Score 8/10. Risk: names only Einstein; careful with "first" (Thomson 1857).

**Hook 4, visual-only twist**
- Line: "Watch the floor of the cup." (6 words)
- Frame 0: side cutaway of a spinning cup, surface swirls, but the camera is low at the floor where leaves slide inward against the swirl; arrows hidden.
- On-screen text: "WATCH THE FLOOR"
- Why: directs eyes to a hidden place; the answer is physically in the frame.
- Score 6.5/10. Risk: subtle motion; needs bright leaves and a clear floor glow.

**Recommended: Hook 1.** It contradicts a gut belief in the first 2 seconds; the crossed-out outward arrows are reused later as the "centrifugal" arrows in Beat 3. Exit: camera tilts from top-down into the side cutaway while the leaves keep moving (continuous).

## 2C. Beat sheet (about 45 s, about 118 words)

| # | Time | Narration | Visual | Camera and purpose | Transition |
|---|---|---|---|---|---|
| 1 | 0-3 | "Stirring should fling tea leaves outward. They do the opposite." | Hook 1 (top-down swirl, leaves going inward against red arrows) | Top-down, slow dolly-in | Camera tilts down 90 degrees into a side cutaway of the same cup |
| 2 | 3-9 | "Stirring spins the whole cup. Spinning tea has higher pressure at the wall, and that push curves it into a circle." | Cutaway: pressure shading (darker toward the wall), surface dip, counter "DIP 3.2 mm" "ΔP 32 Pa" | Small orbit about 5 degrees on the held cup; adds depth | Dolly down to the floor |
| 3 | 9-15 | "In the middle of the cup, the push matches the spin. So the tea just circles." | Arrows: pressure push (inward, cyan) = circling need (salmon), balanced; leaves rest on floor | Tilt/crane down toward the floor; points at the cause | Push into the thin floor layer |
| 4 | 15-21 (re-hook) | "But at the floor, friction slows the tea. Same push, less spin. Now the push wins." | Micro-zoom into the 0.4 mm layer: spin arrows shrink toward the floor, pressure arrows stay the same size; counter "FLOOR LAYER 0.4 mm" | Dolly-in (micro-zoom), then hold; do not move while counter reads | Cyan arrows turn into a flow line carrying a leaf |
| 5 | 21-28 | "So tea flows inward along the bottom, carrying the leaves. It rises in the middle, loops out along the top, and down the wall." | Whole cup: the donut-shaped loop with streamlines; leaves ride the floor stream and pile up at the centre | Dolly-out to show the full loop (payoff) | Pile becomes a heap; camera cranes up |
| 6 | 28-34 | "Einstein described this in 1926, to explain why rivers curve. The same loop piles sand on the inside of a bend." | Cup shape unfolds into a river bend viewed from above; helical flow arrows; sand pile on the inside | Crane up to aerial; object transformation (cup becomes river) | River bend shrinks back into the cup |
| 7 | 34-39 | "It also brakes the spin. Stir, and in tens of seconds it stops. Friction alone would take most of an hour." [?] check before VO | Two clocks on counter: "SPIN-DOWN: ~10-40 s" vs "VISCOSITY ONLY: ~40 min" (labelled estimate) | Wide static framing (no move while reading numbers) | Prof steps in with a mug |
| 8 | 39-45 | "To dodge the leaves, stir, wait a moment, then sip from the edge. Where else have you seen a swirl pile things up?" | Prof stirs, leaves heap in the middle, sips from the rim; question text | Wide on Prof | End |

Beat 7 contains an unmeasured estimate; either time a real cup first or soften to "stops far faster than friction alone would allow". The tip is derived from the mechanism **[C]**, not a published recommendation.

## 2D. Retention devices
- **Open loops:** 0-3 s "the opposite" (why?), closed at 21-28 s; at 9-15 s "in the middle of the cup the tea just circles" implies "so what changes?", closed at 15-21 s by the floor friction; at 28 s "same loop in rivers" opens the weather/river curiosity.
- **Re-hook at 15-21 s:** friction at the floor flips who wins; the micro-zoom into a 0.4 mm layer.
- **Visual surprises:** pressure shading; the donut loop revealed by dolly-out; cup morphing into a river bend; the two clocks.
- **Instagram:** quiz sticker "Where do stirred tea leaves end up? Rim / Middle / Spread out." (answer Middle). Follow with a second story: "Try it with coffee grounds or cocoa and tell me." Poll option: "Do you stir clockwise?" (pure engagement, no science claim).

## 2E. Accuracy guardrails (do NOT say)
- "Einstein discovered/invented this." Use "Einstein described / used it to explain rivers", and "Thomson saw it first" only if checked.
- "Centrifugal force pushes the leaves in" or "the leaves are pulled by a whirlpool".
- "Coriolis force" (Earth's) as the cause.
- "Leaves are lighter than tea" (Einstein says heavier).
- Any exact spin-down time or radial flow speed without a measured cup.
- "Tea bags do this too" (unverified; bags are tethered or confined).
- "Hurricanes or weather work exactly like this" without qualifying. Tandon & Marshall use the same boundary-layer idea for low and high pressure systems, but keep it as "same idea", not "same thing".
- Anything about the Euler singularity as "proved".

---

# 3. EARBUD / CHARGER CORDS knot themselves

## 3A. Verified science

### Primary study
Raymer & Smith, "Spontaneous knotting of an agitated string", PNAS 104(42):16432-16437 (2 Oct 2007), https://pmc.ncbi.nlm.nih.gov/articles/PMC2034230 (DOI 10.1073/pnas.0611320104). Abstract (read via Europe PMC): a string tumbled in a box formed complex knots "often within seconds"; above a critical length the knotting probability rises sharply then **saturates below 100%**; 120 knot types up to 11 crossings in **3,415 trials**; all prime knots up to 7 crossings observed; probability falls roughly exponentially with knot complexity; the authors propose a model of random "braid moves" of the string end. **[S]**
Companion commentary: Belmonte, PNAS, https://pmc.ncbi.nlm.nih.gov/articles/PMC2077237 **[S]**.

### Key details from the paper body **[S]** (via PMC page)
- Setup: cubic acrylic boxes (widths 0.10, 0.15, 0.30 m) rotated about a horizontal axis; main string 3.2 mm diameter, about as stiff as cooked spaghetti; standard condition one rev/s for 10 s.
- **No knots below 0.46 m.** P rises sharply to about 1.5 m, then **plateaus at about 50%** (about 55% at 3 m in the 0.30 m box).
- Box width matters (3 m string): **26% / 50% / 55%** for 0.10 / 0.15 / 0.30 m boxes. So a snug container roughly halves knotting.
- Agitation: slower tumbling (0.33 rev/s) 29/52/57%; 3 rev/s only 8/17/20% (centrifugal pinning); 30 s tumbling raised P (30/74/63%).
- Stiffness: thinner, more flexible string (1.7 mm) reached 65% at 3 m and 85% at 4.6 m (0.15 m box); stiff 8 mm tubing: 20% at 3 m.
- Mechanism: the string tends to coil like a hose; knots nucleate at the **end** ("knots can only nucleate at the ends"); the end weaves over and under neighbouring segments ("braid moves"); the model needs more than one coil (threshold circumference of about 0.5 m for the 0.15 m box).
- Knots can untie as well: the model allows the free end to unbraid the knot.

### Back-of-envelope numbers
All **[C]**.
- Coil threshold: pi * box width. 0.15 m box: 0.47 m, matches the 0.46 m cut-off **[S]** for that box. 0.10 m box: 0.31 m (paper's figure is about 0.4 m, so do not claim an exact rule).
- A 1.2 m earbud cable is about 2.6x the 0.46 m threshold; it sits on the **plateau region** of their curve. A pocket is not a rotating cube, so the 50% is a lab number, not a prediction for pockets **[?]**.
- Animatable curve: P(L) = 0 for L < 0.46 m, steep rise to about 50% at 1.5 m, flat to 6 m (main string, 1 rev/s, 10 s, 0.15-0.30 m box).
- Animatable bars: P vs box width 26/50/55%; P vs speed 17/50/20%.
- Counter ideas: trials 0 to 3,415; knot types 0 to 120; crossing number of the current knot.

### Common wrong explanations
- "It's bad luck / bad cable quality / magnets / static." None of these appear in the study; geometry and motion are enough.
- "Neat coiling prevents it." The study says nothing; one popular article says coiling alone may not be enough (https://www.childrensmuseum.org/stories/why-earbuds-get-tangled **[?]**, secondary).
- "Entropy guarantees every long cord will knot." Belmonte frames it as "long things get tangled", but the paper itself shows knotting is **kinetically limited**, saturating below 100% for stiff strings.
- "It happens only at the end of a long time." Complex knots appeared within seconds.
- "The study tested earbuds." It tested 3.2 mm string in a box. The paper does not discuss earbuds or phones.

### What is debated or unknown
- **Transfer to real life:** a rotating box is not a pocket or bag. Nobody (in what I found) has measured earbuds in pockets with this protocol.
- Whether the tip "secure the free ends" works: it follows from the nucleation-at-the-end finding but is **untested** **[?]**.
- I found no replication study in this session. Treat the numbers as one lab's results.
- Real earbud cables (Y-split, thin, springy) differ from uniform string.

## 3B. Hooks

**Hook 1, myth bust (my pick)**
- Line: "You never tied that knot. The cord did." (8 words)
- Frame 0: a cord mid-tumble inside a see-through box; wobble, loop; at about 2.2 s a knot snaps tight with a crossing counter flashing "3 CROSSINGS" and a pause frame. Prof Pixel peeks in from a corner.
- On-screen text: "WHO TIED THAT?"
- Why: shifts blame, personal pain point, pairs a moving shape with a count.
- Score 8/10. Risk: needs the pause to land exactly on the VO "cord did".

**Hook 2, direct challenge**
- Line: "Will this cord knot itself in ten seconds? Yes or no?" (11 words)
- Frame 0: straight cord in a box, box starts rotating; a ten-second timer top-left; big "YES / NO" buttons. At 3 s, still unresolved (answer later).
- On-screen text: "KNOT? Y / N"
- Why: forced prediction; comment/poll friendly.
- Score 7/10. Risk: the answer is "about half the time", so the payoff is lukewarm unless the video also explains why.

**Hook 3, surprising claim**
- Line: "A loose cord can tie a seven-crossing knot in seconds." (10 words)
- Frame 0: a tumbling cord, crossing counter ticking 0, 3, 5, 7; box shakes.
- On-screen text: "7 CROSSINGS. 0 HANDS."
- Why: big, odd, number-led; readable without sound.
- Score 7/10. Risk: "can" is true of the lab string; 7-crossing knots were rare relative to simpler ones; avoid implying it is typical.

**Hook 4, visual-only twist**
- Line: "Watch this cord. Do not blink." (6 words)
- Frame 0: a neat pair of earbuds with a counter "KNOTS: 0"; the box tumbles, camera hard-locked; at 2.5 s a knot appears and the counter flips to 1.
- On-screen text: "KNOTS: 0" then "KNOTS: 1"
- Why: pure visual surprise; fast.
- Score 6/10. Risk: it only works if the knot shape reads at phone size.

**Recommended: Hook 1.** It is personal, funny, and creates the gap "how can a cord tie itself?" Its last frame (zoom into the knot) leads to the box and the 2007 lab (continuous).

## 3C. Beat sheet (about 45 s, about 120 words)

| # | Time | Narration | Visual | Camera and purpose | Transition |
|---|---|---|---|---|---|
| 1 | 0-3 | "You never tied that knot. The cord did." | Hook 1 | Close on the tumbling cord, slight follow | Dolly into the knot (it becomes the lab box) |
| 2 | 3-9 | "In 2007, physicists in San Diego tumbled a string in a box. Knots formed within seconds." | Box with cord, counters: trials to 3,415 (time-lapse), "10 s" | Dolly-out to show a lab bench and box (context) | The box becomes the axis of a graph |
| 3 | 9-15 | "Under about half a meter, never a knot. Longer strings knotted about half the time." | Box morphs into the P-vs-length curve: flat at 0 until 0.46 m, steep rise, plateau at about 50%; marker for a 1.2 m earbud cable | Slow pan along the length axis (cause to effect); hold while numbers read | Marker for earbuds pulses |
| 4 | 15-21 (re-hook) | "But the knot is not random. It starts at one loose end." | Zoom into the coil in cross-section: the end highlighted in salmon, others grey | Dolly-in on the end (point at the cause) | The end begins to move |
| 5 | 21-28 | "The cord coils like a hose. Then the free end weaves over and under the loops. Each weave adds a crossing." | Schematic braid moves (labelled "simplified"): the end passes over, under, over; counter 3, 5, 7 crossings; knot tightens | Orbit about 5 degrees on the schematic (depth); payoff | Counter becomes a bar chart |
| 6 | 28-34 | "In 3,415 trials they saw 120 different knots. Simple ones were common, complicated ones rare." | Bar chart of knot frequency falling with crossing number (labelled "exponential drop") | Dolly-out; show shape of the distribution | Chart morphs into three boxes of different widths |
| 7 | 34-40 | "Box size matters. In a snug box, knots roughly halved. So give your cords a tight case." | Three boxes: 26% / 50% / 55%; 10 cm box highlighted; earbud case icon | Pan across the three boxes (compare); static while numbers read | Snug box becomes the case |
| 8 | 40-45 | "And keep the loose end tucked. Which cord has betrayed you most: wired earbuds or chargers?" | Prof pinches the end into the case; end card with two icons | Wide to close on Prof (CTA) | End |

Tips: smaller box is data-backed **[S]** (26% vs 55%). "Tuck the loose end" is inferred from the end-nucleation finding **[?]**; add "should help" in the VO or leave it on-screen as "my guess". Shorter or stiffer cables knotting less is also in the paper (stiff tubing 20% vs 50%, none below 0.46 m) but is not a practical tip for earbuds.

Production risk: faithful 3D knotting animation is the hardest of the three; the braid schematic above is the cheap, honest route. Label it "simplified".

## 3D. Retention devices
- **Open loops:** 0-3 s "who tied it?" closed at 21-28 s; 9 s "about half the time" with "but not randomly" at 15 s; 28 s "can you stop it?" closed at 34-45 s.
- **Re-hook at 15-21 s:** "The knot is not random. It starts at one loose end."
- **Visual surprises:** snap-knot at 2.2 s; graph rising out of a lab box; crossing counter; box widths comparison.
- **Instagram:** quiz "How often did a 1.5 m string knot in 10 s of tumbling? 5% / 50% / 95%" (answer: about 50%). Poll "Wired or wireless, which one do you trust?" or "Wrap on fingers or stuff in pocket?".

## 3E. Accuracy guardrails (do NOT say)
- "Half of all earbuds knot in your pocket." The 50% is for a 3.2 mm string in a rotating box.
- "Scientists proved how to untangle / prevent it." The paper explains formation, not prevention.
- "Entropy makes knotting inevitable." Not what the paper shows.
- "Always coil / always wrap your cords this way," as an evidence-based rule.
- "0.46 m is a universal safe length." It is the minimum length for that setup (box and string).
- "The scientists studied earbuds" or "phone chargers".
- "3,415 knots." It was 3,415 **trials**.
- "Magnets, static or cable quality" as causes.

---

# 4. Comparison and production order

| Criterion (1-10) | Ketchup | Tea leaves | Earbuds |
|---|---|---|---|
| Relatability | 9 | 6 (loose leaf only; widen with "coffee grounds") | 10 |
| Hook strength | 8.5 | 8 | 8 |
| Visual payoff (and cost to code) | 8.5 (particle network, log curve, plate) | 9.5 (cutaway flow, micro-zoom, river morph) | 6.5 (3D knotting is costly; braid schematic is honest but less spectacular) |
| Scientific certainty | 8 (solid mechanism; numbers method-dependent; yield-stress semantics debated) | 9.5 (textbook, consistent sources) | 6.5 (one 2007 lab study, string in a box, no found replication or pocket study) |
| Total | **34.5** | **33** | **31** |

**Recommended order: 1) Ketchup, 2) Tea leaves, 3) Earbuds.**
- **Ketchup first:** a felt experience, a built-in "nothing then flood" hook, cheap shape-based visuals (particles, gauge, log graph), and a clear, honest payoff. Avoid brand numbers.
- **Tea leaves second:** the cleanest science and the best 3D-feeling cutaway and micro-zoom; slightly lower relatability, so promote with "coffee grounds, cocoa, glitter in a glass" in captions.
- **Earbuds third (but highest comment potential):** best engagement bait; do it after you have a rotating-box or braid-schematic asset, and keep the "lab string, not your pocket" caveat in the video (Beat 2-3). If reach matters more than visuals, swap it with tea.

## Source list (all read this session unless marked)
- Raymer & Smith PNAS 2007: https://pmc.ncbi.nlm.nih.gov/articles/PMC2034230 ; Belmonte commentary: https://pmc.ncbi.nlm.nih.gov/articles/PMC2077237
- Einstein 1926 quote via Bowker: https://searchanddiscovery.com/documents/Einstein/albert.htm ; overview: https://en.wikipedia.org/wiki/Tea_leaf_paradox
- Tandon & Marshall 2010: https://dspace.mit.edu/handle/1721.1/118473 ; Heavers & Dapp 2010: https://docs.rwu.edu/fcas_fp/858 ; Rhines lab notes: https://www.atmos.washington.edu/~dargan/509/lab5.pdf ; MIT 18.354 Ch. 22: https://ocw.mit.edu/courses/18-354j-nonlinear-dynamics-ii-continuum-systems-spring-2015/e643bddef224a1cf540f905c5ac8b7a4_MIT18_354JS15_Ch22.pdf ; Barkley: https://arxiv.org/abs/1902.05993
- Netzsch AN250 (yield stress): https://analyzing-testing.netzsch.com/en/application-literature/why-do-you-hit-the-end-of-your-ketchup-bottle-yield-stress-analysis ; AN355 (flow process): https://analyzing-testing.netzsch.com/en/application-literature/from-the-bottle-to-the-plate-flow-process-of-ketchup
- Panovska et al. 2009: https://cjfs.agriculturejournals.cz/pdfs/cjf/2009/03/04.pdf
- Stickland / Futurity: https://www.futurity.org/ketchup-physics-rheology-1321922-2/
- Barnes & Walters 1985: https://www.doi.org/10.1007/BF01333960 ; Barnes 1999: https://www.doi.org/10.1016/S0377-0257(98)00094-9 ; 2017 follow-up: https://link.springer.com/article/10.1007/s00397-017-0998-z
- Secondary and unverified: https://www.childrensmuseum.org/stories/why-earbuds-get-tangled ; https://arxiv.org/pdf/2503.23847
