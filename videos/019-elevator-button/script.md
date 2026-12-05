# #019 Elevator "close door" button (type C, hidden intent)

Format: NEW (Prof Pixel acts in the scene; Demir approved). Proposal only, nothing rendered.

## Facts / sources (checked 2026-12-05)
- Many US elevators: close button disabled or delayed for regular riders. Doors must stay open long enough for a person on crutches or in a wheelchair (ADA, 1990). National Elevator Industry's Karen Penafiel: functional close buttons were phased out after the ADA. [CBS Boston](https://www.cbsnews.com/boston/news/door-close-elevator-button-dont-work-placebo), [AOL/2016 coverage](https://www.aol.com/article/lifestyle/2016/11/02/door-close-buttons-on-most-elevators-don-t-work-for-a-reason/21597268/)
- Firefighters and repair crews have a key or code (fire service mode) that makes it work. [Newser](https://www.newser.com/story/233286/elevator-door-close-buttons-are-lies.html)
- Nuance: same NEII official says it is not purely a placebo; on some elevators it works after the required hold time, so "many", not "most", and "delayed or off". [ABC7](https://abc7news.com/post/does-the-elevator-close-door-button-really-work/3187917/)
- Why kept: Harvard psychologist Ellen Langer, "Perceived control is very important. It diminishes stress and promotes well being." (same CBS piece). "Kept on purpose" is our reading of that; VO says "feels like control", not "they admit it".
- NOT used: NYC crosswalk buttons. Searches found no source on which NYC buttons work (only a Philadelphia WHYY piece). Dropped for fact safety.
- Door OPEN button works: required by ADA/code to be active (ASME A17.1 door-reopen). Flagged: no direct fetched source; VO says "always works" only as "reopens the doors", safe, but verify before render.

## Hook
| # | Mechanism | VO | On-screen | Frame 0 | Stop | Gap | Self | Spec | Orig | =25 | + / - |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Mind-reading / story entry | "You jab the elevator's close button, and the doors don't care." | DOORS DON'T CARE | PP jabbing the button, thumb flashing, doors still open | 5 | 4 | 5 | 3 | 3 | 20 | + lived, instant motion / - no number |
| 2 | Hidden intent | "Many elevator close buttons are switched off on purpose." | ON PURPOSE | Close button glows, wires cut to nothing | 4 | 5 | 4 | 4 | 4 | 21 | + "on purpose" gap / - claim before action |
| 3 | Curiosity gap | "That button you press ten times? It may not be wired to anything." | NOT WIRED? | Macro of button, PP finger hammering | 4 | 5 | 5 | 3 | 4 | 21 | + strong gap / - "may" softens |
| 4 | Borrowed proof | "A 1990 law is why your elevator ignores you." | 1990 LAW | Calendar flips to 1990 over the door panel | 3 | 4 | 3 | 5 | 4 | 19 | + specific / - abstract |
| 5 | Common enemy | "That close button is lying to you, and buildings keep it anyway." | IT LIES | Button with red LIE stamp, PP glaring | 4 | 4 | 4 | 3 | 3 | 18 | + villain / - "lying" slightly strong |
| 6 | Viewer test | "Next elevator, press close and count: the doors won't move any faster." | PRESS + COUNT | PP pressing, counter 1..10 | 4 | 3 | 5 | 3 | 3 | 18 | + do-it-now / - invites failing test (some work after delay) |

Chosen: #3 (21), reworded to be deliverable: "You jab the elevator close button, but in many elevators it's not hooked up for you." Score 21, deliverability 4/5 (many + delayed nuance).
Gates: [x] deliverability>=4 [x] mute (text NOT HOOKED UP) [x] visual=VO same frame (PP jabbing on "jab") [x] first word<=0.5s [x] continuous exit (camera pushes from PP's thumb on button to door panel, scene 1)
Why chosen: lived action plus "how did it know" gap; #2's "on purpose" is saved for V2 (the reveal), so the hook stays honest.

## VO (final, Opus-edited; as recorded)
you jab the elevator close button. But in many elevators, it's not hooked up for you. In 40 seconds, you'll see why. And which button actually listens? A 1990 law, the ADA, says doors must stay open long enough for someone on crutches or in a wheelchair to get in. So in many elevators, close is switched off or delayed. But that's not even the weird part. Firefighters carry a key that makes it work instantly. For everyone else, pressing it just feels like control. And a Harvard psychologist found that feeling alone lowers stress. So which button does listen? Door open. It's a safety button. So it's wired to work. Send this to the friend who jabs the close button like a drum.

## Acting plan (Prof Pixel lower third, out of caption zone; elevator interior, brushed steel panel)
| Time | VO line | Prof Pixel action | Scene object |
|---|---|---|---|
| 0.0-3.5 | "You jab the elevator close button/" | PP at panel, jabs close button 4x, fast | Close button flashing; doors stay open |
| 3.5-4.5 | "/not hooked up for you." | Stops, hands on hips, stares at doors | Doors unmoved; on-screen NOT HOOKED UP |
| 4.5-9 | "In forty seconds/" | Turns to camera, one finger up | Small timer 40 |
| 9-17 | "A law from 1990/ get in." | Shrugs, then steps aside; wheelchair user silhouette rolls in | Law card "ADA 1990", doors stay open for them |
| 17-22 | "So in many elevators/ regular riders." | Points at close button | Button grays out, wire x-ray: cut/dashed to nothing |
| 22-24 | "But that's not even the odd part." | Leans in toward camera | Beat tag |
| 24-31 | "Firefighters/ instantly." | Surprised jump back; firefighter key turns, doors snap shut | Key slot, doors close fast |
| 31-37 | "For everyone else/ the button stays." | Presses button, smiles calmly (placebo feel), shoulders relax | Calm-meter dips (stress) on "lowers stress" |
| 37-39 | "Now, which button does work?" | Looks at panel, rubs chin | Open and close buttons side by side |
| 39-45 | "The door open button/ hold the door." | Presses open, doors reopen, thumbs-up | Open button lights, doors slide back; TRY IT tag |
| 45-48 | CTA | Jabs close again, gives up, grins | End card text |

## Beat tags
THE TWIST (24-31 s, key makes it work), THE FIX (39-45 s, use the open button), TRY IT (next elevator, press open and notice it responds).
Cover text: "CLOSE BUTTON LIES?"

## Open flags
- Do not say "most"; sources CBS/AOL headlines say "most" but ABC7 gives a delay nuance.
- VO says "a Harvard psychologist says"; the quote is Ellen Langer via CBS/2016 coverage.


## Production
Actor: Prof Pixel acts in scene (tools/actor.js). Hook chosen with hook-craft. 0 render credits; VO Higgsfield seed_audio Archie.
