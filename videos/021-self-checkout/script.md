# #021 Unexpected item in the bagging area

Format: NEW (Prof Pixel acts in the scene). Topic filter: lived moment (kiosk alert), "how did it know" gap, hidden system (weight database + scale) showable in <45 s.

## Hook
| # | Mechanism | VO | On-screen | Frame 0 | Stop | Gap | Self | Spec | Orig | =25 | + / - |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Hidden system | "The bagging area is a scale. It knows what each item should weigh." | IT WEIGHS EVERYTHING | Prof Pixel stands on the bagging shelf, scale needle jumps, a card reads "Bananas, 0.4 lb" | 3 | 4 | 5 | 4 | 3 | 19 | + the reveal is in the first sentence / - a statement, gap only medium |
| 2 | Lived oddity | "Why does self-checkout say unexpected item when you scanned everything?" | YOU SCANNED IT. ALERT? | Prof Pixel holds a bag, red light flashing above the kiosk | 4 | 4 | 5 | 3 | 2 | 18 | + everyone has lived it / - most expected framing |
| 3 | Myth flip | "Self-checkout isn't watching your groceries. Often, it's weighing them." | WEIGHED, NOT WATCHED | Prof Pixel waves at a lens, kiosk ignores him, scale under the shelf quietly reads numbers | 4 | 4 | 4 | 3 | 4 | 19 | + flips "it's watching me" / - some stores do use cameras, needs "often" |
| 4 | "You" story | "You scanned it. You bagged it. Still, unexpected item." | UNEXPECTED ITEM? | Prof Pixel drops one apple in the bag, screen flashes red | 4 | 3 | 5 | 2 | 3 | 17 | + instant scene / - no hidden system named |
| 5 | Lived oddity (own bag) | "Why does self-checkout panic when you bring your own bag?" | WHY YOUR BAG BREAKS IT | Prof Pixel drops a tote on the scale, red alert over him | 4 | 4 | 5 | 4 | 3 | 20 | + specific, current / - own-bag claim rests on forum-grade sources, so used only as a hedged beat |

Chosen: #1 (19/25, deliverability 5/5). #5 scores higher but deliverability 4; its idea is used as a hedged "can" beat in value 2.
Gates: [x] deliverability>=4 [x] mute [x] visual=VO same frame (needle jumps on "scale") [x] first word <=0.5 s (start on "The") [x] continuous exit (camera dollies from the shelf into the scale, scene 1 is the same scale in x-ray view)
Why chosen / what changed: safest and most checkable; the reveal is stated, then the gap ("why does it fire when I did nothing wrong?") is opened in the VO.

## Facts (checked)
- The bagging area sits on a scale (the patent calls it a security scale under the bagwell). Scanned items are placed in bags resting on it.
- The system compares the weight it senses to weights stored for that item identifier, within a tolerance range. [patent US6779722, opened]
- No public tolerance number. Not stated in VO.
- Banana weight "0.4 lb" on screen is an illustrative example only, not from a source. Label it "example" on screen.
- Unscanned or extra objects (a bag, a purse, a phone) add weight the database did not expect, which can trigger the alert. A patent application describes a bag on the platform looking like an unscanned item [search result only, not opened].
- Some kiosks have an "own bag" option that tells the machine to expect the extra weight [forum/search only, not opened]. VO says "some kiosks" and "can". Not all stores have it.
- Some stores also use cameras. VO does not say "all kiosks only weigh".
- Tone: honest-customer side. No tips to beat the scale.

## VO (final, Opus-edited; as recorded)
The bagging area is a scale. It knows what each item should weigh. In 40 seconds, you'll know how it catches you, and how to stop the warning. Scan a banana, and the kiosk looks up what bananas usually weigh. Then the scale checks that your bag got about that much heavier. So why does it complain when you scanned everything? Because it also watches for weight that nobody scanned. Your own tote bag counts. So do your phone, your keys, or your elbow on the shelf. The fix: on many kiosks, tap the own bag button first. If yours has none, keep everything else off the shelf, or ask the attendant. Send this to the friend who always gets the unexpected item warning.

## Acting plan
Scene objects: self-checkout kiosk with screen, barcode scanner, bagging shelf with scale (x-ray: needle and number), database card (example: "Bananas, 0.4 lb", label EXAMPLE), banana, tote bag, red alert light, attendant light, "OWN BAG" button on the screen.

| Time | VO line | Prof Pixel does | Scene |
|---|---|---|---|
| 0.0-3.5 | "The bagging area is a scale. It knows what each item should weigh." | pointUp, then point at the shelf | needle jumps, card "Bananas, 0.4 lb" (EXAMPLE), camera pushes into shelf |
| 3.5-7.0 | "In 40 seconds, you'll know how, and what to do when it fires." | hips, then thumb | kiosk wide, 40 s tag |
| 7.0-15.0 | "Scan a banana [cut] about that much." | press (scanner), then explain | banana crosses the scanner, database card appears, bag drops on scale, needle rises to match, green tick |
| 15.0-18.0 | "But you scanned everything, so why the alert?" | shrug | needle stops, red alert light |
| 18.0-24.0 | "The kiosk allows a small wiggle, not a big one." | think, then hold (hands apart, small gap) | tolerance band around the needle, small bump stays inside, big bump leaves it |
| 24.0-29.0 | "A tote bag can add weight it never expected." | carry (tote), then shock | tote on shelf, needle overshoots band |
| 29.0-32.0 | "And there may be a button for that." | pointUp | kiosk screen highlights "OWN BAG" |
| 32.0-37.0 | "Some kiosks have an own bag option [cut] before you scan." | press (button), thumb | button pressed, band widens, needle stays calm |
| 37.0-41.0 | "If yours does not, ask the attendant to clear it." | wave | attendant light blinks, alert clears |
| 41.0-45.0 | "Send this to the friend who always gets the bagging area warning." | cheer | wide shot, CTA |

## Beat tags
THE REVEAL (0), THE GAP (15), THE FIX (29), SEND THIS (41).
Cover text (<=5 words): UNEXPECTED ITEM? IT WEIGHS.

## Sources (opened)
- US patent 6779722, "Updating a database of weights at a self-checkout terminal" https://patents.google.com/patent/US6779722 (opened: weight compared to stored weights within a tolerance range, security scale under bagwell)
- Seen in search results only, not opened: patents.justia.com/patent/20230105020 (bag looks like unscanned item), forum posts on an "own bag" button.

## Production
Actor: Prof Pixel acts in scene (tools/actor.js). Hook chosen with hook-craft. Nothing produced; waiting for Demir's OK.

## Opus edit
Hook kept. Replaced the 'tote adds weight it never expected / wiggle' beat with the real logic (patent US6779722): the scale flags weight change with no matching scan; own bag, phone, keys, elbow are all unscanned weight. Own-bag button hedged ('many kiosks').
