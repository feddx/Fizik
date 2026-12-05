# #020 Gas pump clicks off by itself (type A, lived oddity)

Format: NEW (Prof Pixel acts in the scene; Demir approved). Proposal only, nothing rendered.

## Facts / sources (checked 2026-12-05)
- Tiny sensing port near the spout tip. Fuel flowing through a venturi inside the nozzle pulls air through a small tube from that port. When rising fuel covers the port, air stops, vacuum builds on the diaphragm, atmospheric pressure moves the diaphragm and trips the latch/shutoff. No electronics. [Hagerty](https://www.hagerty.com/media/maintenance-and-tech/how-the-venturi-effect-enables-gas-pump-shutoffs-and-carburetors/), [ABC News Answer Geek](https://abcnews.go.com/Technology/story?id=119483), [HowStuffWorks](https://auto.howstuffworks.com/question25.htm)
- Splashback can cover the hole and trip early; some newer nozzles use other designs (Jalopnik), so VO says "most nozzles".
- Don't top off: Oregon DEQ states topping off causes drips and spills, wastes fuel and can make vapor recovery equipment (in vehicles and at pumps) malfunction. [Oregon DEQ](https://oregon.gov/deq/aq/programs/Pages/Top-Off-Ban.aspx). Vehicle ORVR routes displaced vapor to an activated-carbon canister (EPA ORVR Q&A archive, webarchive.library.unt.edu orvrq-a). NOT claimed: "ruins the canister" (weakly supported); NOT claimed: EPA directly says "don't top off" (no EPA page found, so the VO gives no agency attribution).

## Hook
| # | Mechanism | VO | On-screen | Frame 0 | Stop | Gap | Self | Spec | Orig | =25 | + / - |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Curiosity gap | "The gas pump knows your tank is full, and there's no sensor in it." | NO SENSOR. IT KNOWS. | PP holding nozzle, fuel number rolling | 4 | 5 | 4 | 3 | 4 | 20 | + contradiction / - "no sensor" needs care (a hole senses) |
| 2 | Story entry | "You're holding the nozzle, the number's climbing, and the pump just stops by itself." | IT STOPS ITSELF | PP gripping handle, handle drops | 4 | 4 | 5 | 3 | 3 | 19 | + lived scene / - generic |
| 3 | Labeling | "If you top off after the click, you're leaking gas into the air." | YOU TOP OFF? | PP squeezing handle after stop | 4 | 3 | 4 | 3 | 3 | 17 | + guilt / - moralizing |
| 4 | Named promise | "It's called a venturi, and a tiny hole in the nozzle runs it." | TINY HOLE | Close-up nozzle tip, hole glowing | 3 | 4 | 3 | 5 | 4 | 19 | + specific / - jargon first |
| 5 | Viewer test | "Next fill-up, look near the tip of the nozzle: that hole is the whole sensor." | FIND THE HOLE | PP peering at spout tip | 3 | 4 | 5 | 4 | 4 | 20 | + do-it-now / - cannot test until later |
| 6 | Cost | "Every time you squeeze past the stop, you pay for fumes." | PAYING FOR FUMES? | Fuel counter ticking with vapor wisps | 4 | 3 | 4 | 3 | 3 | 17 | + loss / - cost is soft, hard to prove |

Chosen: #1, reworded for truth: "The gas pump knows your tank is full, with no battery and no wires." Score 20 (Orig 4, Gap 5), deliverability 5/5. "No sensor" dropped since the hole is a sensor.
Gates: [x] deliverability>=4 [x] mute (NO BATTERY. NO WIRES.) [x] visual=VO same frame (PP at pump, handle) [x] first word<=0.5s [x] continuous exit (camera pushes from handle down to spout tip into scene 1)
Why chosen: contradiction plus lived moment (everyone has felt the stop); the hole reveal is a clean payoff.

## VO (final, Opus-edited; as recorded)
The gas pump knows your tank is full, with no battery and no wires. In 40 seconds, you'll see the tiny hole that does it. Near the tip of the nozzle is a small hole. As gas flows, it sucks air in through that hole, like a straw. That's called a venturi. But what happens when the tank fills? Gas covers the hole. The air stops, the suction yanks a rubber diaphragm, and a latch lets go. So why not squeeze in a little more? That extra squeeze can spill gas and flood the system that catches fumes. Stop at the first shutoff, next fill up, look for the hole near the tip. Send this to the friend who tops off after the click.

## Acting plan (Prof Pixel lower third; gas station, pump island; x-ray cutaway of the nozzle)
| Time | VO line | Prof Pixel action | Scene object |
|---|---|---|---|
| 0.0-3.5 | "The gas pump knows/ no wires." | PP holds nozzle in a tank, gallons counter climbing, then handle drops and PP jumps back, surprised | Pump display; handle latch snaps off |
| 3.5-8 | "In forty seconds/" | Turns to camera, holds up one finger | Timer 40, spout tip glow |
| 8-15 | "Near the tip/ like a straw." | Points at the tip, leans in | X-ray nozzle; small hole callout; air arrows entering the hole |
| 15-17 | "This is called a venturi." | Hands on hips, nods | Label VENTURI after the plain image |
| 17-19 | "But what happens when the tank fills?" | Lifts nozzle, looks at tank, shrugs | Beat tag |
| 19-29 | "Gas rises/ handle drops." | Leans in; at "handle drops" jumps back again | Fuel level covers hole, arrows stop, diaphragm bows, latch releases |
| 27-29 | (latch lets go, hold the beat) | Thumbs-up | Empty wire icon crossed out; THE TWIST tag |
| 31-33 | "Now, why not squeeze/?" | Squeezes handle, shakes head | Counter ticks, fuel spits |
| 33-39 | "Because that extra squeeze/ fumes." | Shrugs, then points at the splash | Spill droplets, vapor wisps toward a canister icon; THE FIX tag |
| 39-42 | "So stop at the first stop." | Hangs nozzle, thumbs-up | Handle hung, counter frozen |
| 42-46 | "Next fill-up, look for the hole/" | Peers at tip, points to hole | Close-up on real-style hole; TRY IT tag |
| 46-49 | CTA | Taps imaginary phone, grins | End card |

## Beat tags
THE TWIST (19-29 s, no electronics, just a hole), THE FIX (33-42 s, stop at the first stop), TRY IT (next fill-up, find the hole near the tip).
Cover text: "NO SENSOR? LOOK."

## Open flags
- "Most nozzles" use this design; some newer designs differ (Jalopnik). Keep VO as "the nozzle", visuals generic.
- Do not attribute the top-off advice to EPA; Oregon DEQ supports spill, waste and vapor equipment claims.


## Production
Actor: Prof Pixel acts in scene (tools/actor.js). Hook chosen with hook-craft. 0 render credits; VO Higgsfield seed_audio Archie.
