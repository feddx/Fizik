# #018 Store gate beeps after you paid

Format: NEW (Prof Pixel acts in the scene). Topic filter: lived moment (exit alarm), "how did it know" gap, hidden system (58 kHz tag) showable in <45 s.

## Hook
| # | Mechanism | VO | On-screen | Frame 0 | Stop | Gap | Self | Spec | Orig | =25 | + / - |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | "You" story | "You paid for everything, and the store gate still goes off on you." | YOU PAID. IT RANG. | Prof Pixel with a shopping bag steps between two gate pillars, red light flashes | 4 | 4 | 5 | 3 | 4 | 20 | + lived and instantly relatable / - not unique wording |
| 2 | Hidden intent | "Those two pillars at the exit are listening for one sound." | LISTENING FOR WHAT? | Prof Pixel stops, looks at the pillars; rings pulse between them | 4 | 5 | 3 | 3 | 4 | 19 | + strong gap / - self-relevance lower |
| 3 | Lived oddity | "Why does the store gate beep at you after you paid?" | PAID. STILL BEEPS. | Prof Pixel shrugs at a flashing gate | 3 | 4 | 4 | 3 | 3 | 17 | + clear / - generic |
| 4 | Myth flip | "The cashier probably didn't forget. The tag came from somewhere else." | NOT THE CASHIER? | Prof Pixel points at the cashier, then at the shoe in the bag | 4 | 4 | 4 | 4 | 4 | 20 | + flips the blame assumption / - "probably" softens |
| 5 | Viewer test | "Check your shoe box. There may be a tag you can't see." | HIDDEN TAG? | Prof Pixel holds a shoe box up to the light | 3 | 4 | 3 | 3 | 4 | 17 | + do-it-now / - a tag is hard to see |
| 6 | Curiosity / specific | "The gate sends a sound-like pulse 58,000 times a second." | 58,000 PULSES A SECOND | Waves between pillars | 3 | 3 | 2 | 5 | 3 | 16 | + specific / - numbers-first, low self-relevance |

Chosen: #1 (20/25, deliverability 5/5). #4 ties for score but its "probably" weakens the stop; its idea is used in the payoff.
Gates: [x] deliverability>=4 [x] mute [x] visual=VO same frame (gate flashes on "goes off") [x] first word <=0.5 s (start on "You") [x] continuous exit (camera pushes into the flashing pillar, scene 1 is the same gate in x-ray view)
Why chosen / what changed: best self-relevance. Hook 2's pillar-listening is used as the VO's value 1.

## Facts (checked)
- Gate sends a short burst, about 58,000 times a second (58 kHz), at acousto-magnetic (AM) tags. A thin metal strip in the tag vibrates at that frequency and keeps ringing after the burst; the gate listens for that ring and alarms.
- Cashier "deactivates" an AM tag by demagnetizing the strip, or removes a hard tag.
- RF tags (8.2 MHz): tiny coil-and-capacitor circuits; the gate sweeps radio frequencies and detects the dip. Deactivated by a pad that makes a micro short, or by a metal detuner label. Not in VO, to keep it simple.
- Why beep after paying: (a) skipped or failed deactivation; (b) "tag pollution", a live tag from another store (stores only deactivate their own system's tags; other systems, or stores without EAS, may leave it live); (c) source tags put in by manufacturers inside shoes, book covers, boxes, which can be hidden and hard to find.
- Tone: do not accuse customers or cashiers. Never encourage removing tags.

## VO (final, Opus-edited; as recorded)
you paid for everything. And the store gate still goes off on you. In 40 seconds, you'll know what it heard and what to do. Those two pillars hum a silent tone, 58000 vibrations a second. Inside the tag, a thin metal strip rings back like a tuning fork, and the gate hears it. But you paid, so why does it still ring? At checkout, the cashier's pad switches that strip off. If that step gets skipped, it stays live. And sometimes nobody skipped anything. Some factories hide tags inside shoes, book covers, and boxes. If the cashier never knew it was there, it walks out with you, still ringing. Go back to the register and ask them to clear it. Send this to the friend who always gets stopped at the exit.

## Acting plan
Scene objects: two white gate pillars with a pulsing ring field between them, cashier counter with a small deactivation pad, shopping bag (orange), shoe box inside the bag with a hidden thin strip glowing in x-ray, a book, store door, receipt.

| Time | VO line | Prof Pixel does | Scene |
|---|---|---|---|
| 0.0-3.0 | "You paid for everything [cut] goes off on you." | Walks out with bag, stops mid-gate, jumps, looks at the red flash | pillars flash red, camera pushes in |
| 3.0-6.0 | "In forty seconds [cut] what to do." | Hands on hips, then points at pillars | rings pulse between pillars |
| 6.0-14.0 | "Those pillars send [cut] gate hears it." | Leans in; tilts head as if listening | x-ray into bag: thin strip in shoe box vibrates and returns a ring to the pillar; label 58,000 / SEC |
| 14.0-16.0 | "But you paid, so why does it still ring?" | Shrugs, palms up | bag back to normal |
| 16.0-22.0 | "At checkout [cut] stays live." | Points at cashier pad, thumbs-up when strip goes grey; then frowns when a strip stays bright | counter, pad icon, strip turns grey vs stays orange |
| 22.0-24.0 | "And sometimes nobody skipped anything." | Surprised, eyebrows up | camera tracks to the bag |
| 24.0-34.0 | "Factories hide tags [cut] still be active." | Points at shoe, book, box one by one | x-ray shows hidden strip inside each; a small tag from another store icon rings |
| 34.0-38.0 | "Go back to the register [cut] clear it." | Walks back to counter, polite wave | cashier pad glows, strip goes grey, gate stays calm |
| 38.0-45.0 | "Send this to the friend  [cut] " | Walks through the gate, thumbs-up, no alarm | wide shot, CTA |

## Beat tags
THE GAP (14), THE FIX (16), THE TWIST (22), THE FIX (34), SEND THIS (38).
Cover text (<=5 words): YOU PAID. IT BEEPED.

## Sources
- Wikipedia, "Electronic article surveillance" https://en.wikipedia.org/wiki/Electronic_article_surveillance (AM 58 kHz, RF 8.2 MHz, deactivation, source tagging, tag pollution from other stores)
- US patent 7830255 "Electronic article surveillance activator/deactivator and method therefor" https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7830255 (deactivation of tags; seen in search results)
- US patent 5081445 "Method for tagging articles used in conjunction with an electronic article surveillance system" https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5081445 (source tagging, seen in search results)


## Production
Actor: Prof Pixel acts in scene (tools/actor.js). Hook chosen with hook-craft. 0 render credits; VO Higgsfield seed_audio Archie.
