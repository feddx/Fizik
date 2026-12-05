# #023 Rain types on your phone

Format: NEW (Prof Pixel acts in the scene). Topic filter: lived moment (phone in the rain), "how did it know" gap (who is typing?), hidden system (a grid under the glass) showable in <45 s without a physics lecture.

## Hook
| # | Mechanism | VO | On-screen | Frame 0 | Stop | Gap | Self | Spec | Orig | =25 | + / - |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | "You" story | "It's raining. You swipe. The phone types things you never touched." | RAIN TYPES FOR YOU | Prof Pixel under an umbrella, raindrops land on his phone, random letters appear on screen | 5 | 4 | 4 | 3 | 4 | 20 | + vivid, relatable / - must show a real ghost-touch effect |
| 2 | Viewer test | "Put one drop of water on your screen. Watch where it thinks you pressed." | ONE-DROP TEST | Prof Pixel sets a water bead on a giant phone, a ghost dot lights up | 4 | 3 | 4 | 4 | 4 | 19 | + visible in seconds / - viewers near water, results vary |
| 3 | Curiosity gap | "Your phone doesn't feel pressure. It feels your finger." | IT FEELS YOU, NOT YOUR TAP | Prof Pixel presses his ear to the glass, a grid glows beneath | 3 | 4 | 3 | 4 | 4 | 18 | + counterintuitive / - sounds like a physics lesson |
| 4 | Myth flip | "Your phone isn't glitching. Rain is tapping it." | NOT A GLITCH | Prof Pixel shakes his phone, drops land and each makes a dot | 4 | 3 | 4 | 3 | 4 | 18 | + blames the right cause / - "tapping" is loose |

Chosen: #1 (20/25, deliverability 4/5; AIP supports "water read as a touch where the moisture is", wording stays "can").
Gates: [x] deliverability>=4 [x] mute [x] visual=VO same frame (letters appear on "types") [x] first word <=0.5 s (start on "It's") [x] continuous exit (camera dollies through the glass into the hidden grid)
Why chosen / what changed: best stop power and a lived moment. Gloves left out (no listed-type source, see Facts).

## Facts (checked)
- Phone screens are capacitive: a tiny electrical charge is transferred to the finger and completes the circuit, and the screen registers that change at the touched point. [AIP Inside Science, opened]
- Water may also conduct like a finger. Capacitive touchscreens may view excess moisture, or a drop of water, the same way as a finger touch. [AIP, opened]
- "Grid under the glass" is the explainer picture of the sensor layer. AIP does not say "grid"; this is the standard layout of capacitive sensors. Light-simplification, keep it visual.
- Fix: wipe the screen and your finger dry. AIP does not give this fix. A Samsung support summary says wipe the screen free of moisture [search only, Samsung pages returned 403, not opened]. UNVERIFIED as a quote; it follows from the mechanism.
- Wet-touch / glove mode: NOT verified for phones. Wikipedia (opened) says some devices have a higher-sensitivity mode for gloves, which can cause unreliable or phantom inputs. Samsung "Touch sensitivity" setting seen in search only. VO does not claim any wet or glove mode.
- Gloves: LEFT OUT. Only sources opened were Wikipedia (Touchscreen: "cannot be used to detect a finger through electrically insulating material, such as gloves"), Juniper Systems support (regular gloves "less conductive") and Gear Patrol. None is a phone-maker FAQ, Elo (403) or a university page, so per the brief no gloves line.
- No claim that a phone "types by itself" in every rain. Wording "can".

## VO (final, Opus-edited; as recorded)
It's raining. You swipe. The phone types things you never touched. In 40 seconds, you'll know why, and how to stop it. Under the glass sits a grid of invisible wires. It finds your finger because your finger pulls a tiny bit of charge from that grid. But a raindrop is not a finger, so why does it count? Water carries charge too. A drop can pull and spread that charge, so the grid reads a touch where you never pressed. So what actually helps? Wipe the screen dry, and dry your finger too. Then tap again. Send this to the friend who texts nonsense in the rain.

## Acting plan
Scene objects: giant phone, umbrella, raindrops, glass layer cut away to show a thin grid of lines with a glowing node at the touched point, charge dots flowing toward the finger, water drop with its own flow of dots, ghost letters on screen, cloth.

| Time | VO line | Prof Pixel does | Scene |
|---|---|---|---|
| 0.0-3.5 | "It's raining. You swipe. The phone types things you never touched." | point at phone, then shock | drops land, random letters appear, camera pushes at the glass |
| 3.5-7.0 | "In 40 seconds, you'll know why, and how to stop it." | hips, then pointUp | camera passes through the glass into the grid |
| 7.0-14.0 | "Under the glass sits an invisible grid [cut] tiny charge from it." | explain, then press (finger on glass) | grid lines, finger touches, dots flow into finger, node glows |
| 14.0-17.0 | "But a drop is not a finger, so why does it matter?" | shrug | water drop on glass |
| 17.0-26.0 | "Water can conduct too [cut] never pressed." | think, then shock | dots flow into the drop and spread, a node glows where no finger is, a ghost letter types |
| 26.0-29.0 | "So what actually helps?" | chin | grid fades to calm |
| 29.0-36.0 | "Wipe the screen dry, and dry your finger too. Then tap again." | carry (cloth), then press | cloth wipes the glass and a finger, ghost nodes vanish |
| 36.0-41.0 | (hold on a clean typed word) | thumb | phone types only what he taps |
| 41.0-45.0 | "Send this to the friend who texts nonsense in the rain." | cheer | wide rainy street shot, CTA |

## Beat tags
THE GRID (7), THE GAP (14), THE TWIST (17), THE FIX (29), SEND THIS (41).
Cover text (<=5 words): RAIN TYPES FOR YOU

## Sources (opened)
- AIP Inside Science, "Why does water confuse my touch screen?" https://www.aip.org/inside-science/why-does-water-confuse-my-touch-screen (opened: capacitive sensing, water read as a finger)
- Wikipedia, "Touchscreen" https://en.wikipedia.org/wiki/Touchscreen (opened: gloves/insulation, higher-sensitivity mode may cause phantom inputs; used only for flags, not in VO)
- Seen in search only, not opened: Samsung support pages (403), Elo support page (403).

## Production
Actor: Prof Pixel acts in scene (tools/actor.js). Hook chosen with hook-craft. Nothing produced; waiting for Demir's OK.

## Opus edit
Light polish only. Gloves left out (no primary source opened).
