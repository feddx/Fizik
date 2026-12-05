# #022 Microwave freezes your video call

Format: NEW (Prof Pixel acts in the scene). Topic filter: lived moment (lunchtime call lag), "how did it know" gap (why would food hurt internet), hidden system (two radios, one lane) showable in <45 s.

## Hook
| # | Mechanism | VO | On-screen | Frame 0 | Stop | Gap | Self | Spec | Orig | =25 | + / - |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | "You" story | "You're mid-call. Someone starts the microwave. Your picture can freeze." | WHY LUNCH FREEZES YOUR CALL | Prof Pixel on a call in a kitchen doorway, face frozen on screen, a figure behind him presses Start | 4 | 4 | 5 | 3 | 3 | 19 | + shared-home scene, safe wording "can" / - topic common online |
| 2 | Viewer test | "Start a video call, then start the microwave. Watch the screen." | VIDEO CALL + MICROWAVE. TRY IT. | Prof Pixel holds a laptop, thumb on Start, call tile begins to pixelate | 4 | 4 | 5 | 3 | 3 | 19 | + viewer is the experiment / - may not reproduce on 5 GHz, so payoff can fail |
| 3 | Analogy | "Your microwave and your Wi-Fi share one tiny radio lane." | ONE LANE. TWO USERS. | Prof Pixel as a traffic cop between a car labeled Wi-Fi and a car labeled oven | 3 | 3 | 4 | 4 | 3 | 17 | + plain image / - declarative, weak stop |
| 4 | Myth flip | "Your internet isn't broken. Your leftovers are in the way." | NOT YOUR INTERNET | Prof Pixel yanks a router cable, shrugs, microwave glows behind | 3 | 3 | 4 | 2 | 4 | 16 | + blames the right culprit / - low specificity |

Chosen: #1 (19/25, deliverability 4/5; wording stays "can freeze", fix is offered as a try, not a promise).
Gates: [x] deliverability>=4 [x] mute [x] visual=VO same frame (figure presses Start on "starts the microwave", picture freezes on "freeze") [x] first word <=0.5 s (start on "You're") [x] continuous exit (camera pushes from the frozen laptop face into the invisible lane between router and kitchen)
Why chosen / what changed: same score as #2 but #2's test can fail at home, so #1 is safer to deliver.

## Facts (checked)
- Microwave ovens and 2.4 GHz Wi-Fi operate on the same frequency, 2.4 GHz. [Gizmodo, opened]
- Ovens are shielded, but leak some energy, which creates radio-frequency interference that can disrupt the Wi-Fi signal. [Gizmodo, opened]
- Fix 1: use equipment on the 5 GHz band, which avoids the microwave's range. [Gizmodo, opened]
- Changing the 2.4 GHz channel can lessen or heighten the effect, depending on the oven. [Gizmodo, opened] Not in VO.
- Not harmful: 2.4 GHz is non-ionizing and the oven should not leak harmful amounts. [Gizmodo, opened] Not in VO. No leakage numbers anywhere.
- Fix 2: moving the router farther from the oven. Distance is NOT addressed by the Gizmodo page. Seen in search results only (a vendor page suggests 10 ft, unverified). VO says only "can help", no distance number. UNVERIFIED.
- Effect varies by oven, router and distance. Not everyone sees it. VO says "can" and "not everyone".

## VO (final, Opus-edited; as recorded)
You're mid-call. Someone starts the microwave. Your picture can freeze. In 40 seconds, you'll know why, and the quick fix. Your Wi-Fi and your microwave use the same invisible lane, 2.4 gigahertz. The oven's metal box and door screen hold that energy in, but a little still leaks out. Near your router, that little bit can drown out your signal. So it isn't your internet. It's lunch. The fix: if your router offers a 5 gigahertz network, join that one. The oven never uses that lane. No 5 gigahertz? Moving the router farther from the kitchen can help. Send this to the friend whose video calls freeze at lunchtime.

## Acting plan
Scene objects: kitchen doorway, laptop with call tile (face pixelates and freezes), microwave with Start button, router with two glowing lane bands (2.4 GHz orange, 5 GHz white), invisible lane drawn as a road, wave lines from the oven, Wi-Fi settings list with "Home" and "Home 5G".

| Time | VO line | Prof Pixel does | Scene |
|---|---|---|---|
| 0.0-3.5 | "You're mid-call. Someone starts the microwave. Your picture can freeze." | idle on the call, then shock | figure presses Start, tile freezes |
| 3.5-7.0 | "In 40 seconds, you'll know why, and the quick fix." | hips, then pointUp | camera pushes into the lane between router and kitchen |
| 7.0-14.0 | "Your Wi-Fi and your microwave both use 2.4 GHz, one invisible lane." | explain, point at router, then oven | router and oven both send into the same orange lane, label 2.4 GHz |
| 14.0-21.0 | "An oven is shielded [cut] drown out your signal." | hold (hands as a box), then think | small leak lines slip out of the oven, wi-fi waves break up |
| 21.0-24.0 | "But not everyone sees this, so how do you tell?" | shrug | two homes: one frozen tile, one smooth tile |
| 24.0-31.0 | "If your router offers a 5 GHz network, join that one [cut] that lane." | press (Wi-Fi list), thumb | list: tap "Home 5G", white lane stays clear |
| 31.0-37.0 | "If it does not, moving the router farther from the kitchen can help." | carry (router), point away from oven | router slides away, waves reach it weaker |
| 37.0-41.0 | (short hold on the smooth call) | cheer | tile smooth while microwave runs |
| 41.0-45.0 | "Send this to the friend whose video calls freeze at lunchtime." | wave | wide kitchen shot, CTA |

## Beat tags
THE LANE (7), THE LEAK (14), THE GAP (21), THE FIX (24), SEND THIS (41).
Cover text (<=5 words): LUNCH FREEZES YOUR CALL

## Sources (opened)
- Gizmodo, "Why does your microwave oven mess with the Wi-Fi connection" https://gizmodo.com/why-does-your-microwave-oven-mess-with-the-wi-fi-connec-1666117933 (opened: shared 2.4 GHz, leak, 5 GHz fix, channels, non-ionizing)
- Seen in search only, not opened: tinkertry.com 5 GHz microwave test, vendor pages on router distance.

## Production
Actor: Prof Pixel acts in scene (tools/actor.js). Hook chosen with hook-craft. Nothing produced; waiting for Demir's OK.

## Opus edit
Removed the unanswered 'how do you tell?' loop; added 'it isn't your internet, it's lunch'. GHz spelled out for TTS. Router-distance fix stays hedged ('can help').
