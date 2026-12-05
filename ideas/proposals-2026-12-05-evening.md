# Hook proposals, 2026-12-05 evening (TEXT ONLY, nothing produced, waiting for Demir's OK)

Scores are 0-5 each: Stop / Gap / Self / Spec / Orig, max 25. Scores guide choice, they do not predict views. No hook below promises virality.
Not repeated: microwave cold middle, hot parked car, phantom jam, key under chin, security gate, elevator close button, gas pump, coffee spill, ketchup, spaghetti, tea leaves, cord knots, butter toast, seatbelt, window wub, falling elevator/coin, paper fold.

Source status legend: [fetched] = I opened the page and read it. [search] = seen only as a WebSearch result/summary, not opened. Anything marked FLAG must be re-checked or softened in script.md.

## Topic filter summary

| # | Topic | Lived moment | "How did it know" gap | Hidden system <45 s | Verdict |
|---|---|---|---|---|---|
| 1 | Microwave vs Wi-Fi | yes (calls freeze at lunch) | yes (why would food hurt internet) | yes (two radios, one band) | PASS. Was idea "E" in the 12-05 reference file, not yet made. |
| 2 | Crosswalk button | yes | yes ("did it hear me?") | yes (timer vs request) | PASS, but 2nd "useless button" after the elevator video (originality risk). |
| 3 | Self-checkout bagging area | yes | yes | yes (scale + weight database) | PASS. Same location as the T-shirt tag reference, different mechanism. |
| 4 | Touchscreen gloves/wet | yes | yes | borderline: must show the hidden grid under the glass, not "capacitance" as a lesson | CONDITIONAL PASS. Drifts to pure physics if script explains electricity. Keep it "the screen is a grid that senses your finger". |
| 5 | Automatic doors | yes | yes | yes (two sensor types) | PASS WITH REFRAME. The premise "it closes on you if you stand still" is mostly wrong for code-compliant doors (see facts). |

---

## 1. Microwave messes up 2.4 GHz Wi-Fi

**Verified mechanism.** Microwave ovens run at about 2.45 GHz, the same band as older/default Wi-Fi (2.4 GHz). Ovens are shielded but leak a little, and the leaked noise sweeps across 2.4-2.5 GHz while the oven runs, so nearby Wi-Fi gets drowned out: slower speeds, lag, dropped calls. Moving the router to 5 GHz, or changing the 2.4 GHz channel, avoids or reduces it.
Sources: Gizmodo explainer https://gizmodo.com/why-does-your-microwave-oven-mess-with-the-wi-fi-connec-1666117933 [fetched]; Univ. of Texas paper on Wi-Fi/oven interference https://users.ece.utexas.edu/~bevans/papers/2011/microwave/WiFiInterferenceICC2011Paper.pdf and PMC review https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3522981/ [search].
**FLAGS:**
- The effect varies by oven, router channel and distance. A paper reports throughput roughly halving during oven use [search], but a viewer on 5 GHz or a newer router may see nothing. A viewer test can fail at home. Script must say "can", "may", "if you are on 2.4 GHz".
- Federal leakage cap (21 CFR 1030.10): 5 milliwatts per square centimeter at about 2 in (5 cm) from the oven surface over its lifetime [search, secondary]. Do not quote unless we open the CFR page. It is also not a health issue (non-ionizing, Gizmodo [fetched]); keep it off screen or say "harmless".
- "Popcorn" is just a flavor of the moment, not special. Do not claim certain foods or buttons matter.

| # | Mechanism | VO (words) | On-screen | Frame 0 (Prof Pixel acts) | S/G/Se/Sp/O | =25 | + / - |
|---|---|---|---|---|---|---|---|
| 1 | Viewer test | "Start a video call, then start the microwave. Watch the screen." (11) | "Video call + microwave. Try it." | Prof Pixel holds a laptop with a call tile, thumb on the microwave Start button; tile begins to pixelate | 4/4/5/3/3 | 19 | + the viewer is the experiment. - may not reproduce at home (5 GHz), so the payoff can fail. |
| 2 | "You" story | "You're mid-call. Someone starts the microwave. Your picture can freeze." (10) | "Why lunch freezes your call" | Prof Pixel on a call in a kitchen doorway, face frozen on screen, a figure behind him pressing Start | 4/4/5/3/3 | 19 | + a scene everyone in a shared home knows, safe wording ("can"). - common-enough topic online, so only mid originality. |
| 3 | Named promise / analogy | "Your microwave and your Wi-Fi share one tiny radio lane." (10) | "Both use 2.4 GHz" | Prof Pixel as a traffic cop between a car labeled Wi-Fi and a car labeled oven on a one-lane road | 3/3/4/4/3 | 17 | + plain image that explains the system. - declarative, weak stop power. |
| 4 | Myth flip | "Your internet isn't broken. Your leftovers are talking over it." (10) | "Not your internet" | Prof Pixel yanks a router cable, shrugs, microwave glows behind him | 3/3/4/2/4 | 16 | + blames the right culprit, light tone. - low specificity, "talking over" is loose. |

**Best: #2** (19/25), deliverability **4/5** (wording stays "can freeze"; end with the 5 GHz or channel fix as a home test, not a promise). Runner-up #1 has the same score but deliverability 3 because the test can fail for the viewer.

---

## 2. Crosswalk "push to walk" buttons

**Verified mechanism (get the nuance right).**
- Many crossing buttons are a request: they tell the signal controller a pedestrian is waiting, so it adds a Walk phase to the next cycle.
- At busy intersections or busy times the controller often gives the Walk phase every cycle ("pedestrian recall"), so pressing changes nothing. Recall is typically used downtown, near schools at arrival/dismissal, and where detection is broken or absent (CDOT guide [fetched]). Boston-style example: some busy intersections give a pedestrian cycle at certain times of day, off-peak a press is required (Wikipedia, Pedestrian crossing [fetched]).
- NYC: NYT, Feb 27, 2004 (Michael Luo) reported that DOT officials said more than 2,500 of the 3,250 remaining walk buttons were essentially mechanical placebos, relics from before computers coordinated signals; the city left them mostly because of removal cost. [search: Boing Boing https://boingboing.net/2004/03/03/nyc-crosswalk-button.html, NPR https://www.npr.org/2004/03/26/1794049/pressing-the-button-to-cross-a-manhattan-street]. Wikipedia also says NYC buttons were deactivated when signals gained a pedestrian phase in every cycle [fetched].
- Some buttons really matter: accessible pedestrian signal (APS) buttons chirp/vibrate and, per federal-style rules, pressing activates both Walk and the accessible features; NYC has APS at about 3,400 intersections (NYC DOT, https://www.nyc.gov/html/dot/html/infrastructure/accessiblepedsignals.shtml [search]). The MUTCD allows an "extended press" function that gives slower walkers a longer clearance time (MUTCD 4I.06 via CDOT guide [fetched]), but CDOT notes such features are not typically installed.
**FLAGS:**
- The 2004 NYC figure is 22 years old. Never say "most buttons today do nothing". Say "in 2004, New York's DOT said...".
- "Many cities run fixed timing at busy hours" is supported (CDOT, Boston example), but "at night the button matters" is my inference from the off-peak/actuation rule, not a quoted source. Say "off-peak, many need your press" or skip the night claim.
- No-feedback buttons are not necessarily fake: most US buttons give no confirmation at all (Wikipedia [fetched]). So "no light or voice = dead button" is false; a viewer test cannot prove a button is dead.
- Do not tell viewers a button is "never connected". Extended-press and APS exist, and where actuation is required, not pressing means you may wait a full cycle.
- NYT article itself was not opened (only coverage). Re-check wording before quoting 2,500 / 3,250.
- Originality risk: second "this button is fake" video after the elevator close button.

| # | Mechanism | VO (words) | On-screen | Frame 0 (Prof Pixel acts) | S/G/Se/Sp/O | =25 | + / - |
|---|---|---|---|---|---|---|---|
| 1 | Hidden intent | "That crosswalk button might not be connected to anything." (9) | "Is this button real?" | Prof Pixel jabs a walk button while a hidden clock gear ticks inside the signal pole | 4/4/5/3/2 | 18 | + strong self-relevance. - echoes the elevator video, and "might" is soft. |
| 2 | "You" story | "You press the button. Sometimes the light was already going to change." (12) | "Button or timer?" | Prof Pixel presses the button, behind the pole a timer wheel is already turning toward Walk | 4/4/5/3/3 | 19 | + the viewer's own habit, honest "sometimes". - needs a quick reveal of when it does matter. |
| 3 | Borrowed proof | "In 2004, New York's DOT said over 2,500 of 3,250 walk buttons did nothing." (14) | "NYC 2004: 2,500 dead buttons" | Prof Pixel holds an old newspaper clipping card next to a button on a pole | 4/3/3/5/3 | 18 | + exact, checkable number. - dated, and "did nothing" is DOT's placebo wording, needs the attribution. |
| 4 | Viewer test | "Next crosswalk, press once, then look for a light or a voice." (12) | "Real button test" | Prof Pixel's finger on a button, a small "WAIT" panel lights next to it | 4/3/5/4/4 | 20 | + gives viewers a thing to do. - flag: no light does not prove a dead button, so the payoff is muddy. |

**Best: #2** (19/25), deliverability **4/5** (keeps "sometimes", shows both cases: timed busy-hour cycle vs a button that is needed off-peak, plus the extended-press/APS nuance). #4 scores 20 but deliverability 3 because the test cannot separate real from fake buttons; could be used only as the closing "look for the light" tip.

---

## 3. Self-checkout "unexpected item in the bagging area"

**Verified mechanism.** The bagging area sits on a scale. When you scan an item, the machine looks up that item's expected weight in a database (by its barcode/UPC). When you place it in the bag, the scale compares the weight change to the stored weight, within a tolerance. A mismatch, such as an unscanned item, a wrong stored weight, or an extra object, triggers the alert and a prompt to rescan or call an attendant. Some systems also learn average weights over time.
Sources: Patent US6779722, "updating a database of weights at a self-checkout terminal" https://patents.google.com/patent/US6779722 [fetched; says there is a tolerance range, no number given, and a security scale under the bagwell]; Patent US6032128 https://patents.justia.com/patent/6032128 [search]; Straight Dope thread (anecdotal) https://boards.straightdope.com/t/self-checkout-at-grocery-store/957589 [search].
**FLAGS:**
- Tolerance is not public as a number. Do not say "within 1 oz" or similar.
- Reusable-bag false alarms are a commonly reported trigger [search, forum-grade]; do not state "bring your own bag always breaks it". Many kiosks have a "my own bag" step (unverified here).
- Some newer stores use cameras or other checks instead of or in addition to the scale (The Grocer, UK, mentions a camera-based system [search]). Avoid "all self-checkouts only weigh".
- Same venue as the existing T-shirt/RFID-tag reference. Different system (weight vs tags), but Demir may feel it is too close. Flag for his call.
- Wording to avoid: anything that sounds like a how-to for shoplifting (swapping items to beat the scale). Keep the story honest customer side.

| # | Mechanism | VO (words) | On-screen | Frame 0 (Prof Pixel acts) | S/G/Se/Sp/O | =25 | + / - |
|---|---|---|---|---|---|---|---|
| 1 | Hidden system | "The bagging area is a scale. It knows what each item should weigh." (13) | "It weighs everything you scan" | Prof Pixel stands on the bagging shelf, a scale needle jumps, a database card reads "Bananas, 0.4 lb" | 3/4/5/4/3 | 19 | + the reveal is in the first sentence. - a statement, not a question, so gap is only medium. |
| 2 | "You" story | "You scanned it. You bagged it. Still, unexpected item. Here's why." (11) | "Unexpected item. Really?" | Prof Pixel holds a bag, red light flashing above the kiosk | 4/4/5/3/2 | 18 | + everyone has lived it. - the most expected framing, low originality. |
| 3 | Myth flip | "Self-checkout isn't watching your groceries. It's weighing them." (8) | "Weighed, not watched" | Prof Pixel waves at a lens, the kiosk ignores him, a scale beneath quietly reads numbers | 4/4/4/3/4 | 19 | + flips the "it's watching me" assumption. - flag: some stores do use cameras, so wording must be "often". |
| 4 | Lived oddity | "Why does self-checkout panic when you bring your own bag?" (10) | "Why your bag breaks it" | Prof Pixel drops a tote on the scale, a red alert pops up over him | 4/4/5/4/3 | 20 | + specific, current, pays off with the weight database. - the "own bag panic" claim rests on forum-grade sources; video must show why (scale expects only known weights). |

**Best: #4** (20/25), deliverability **4/5** if the script frames it as "many kiosks flag a reusable bag because it adds weight the database doesn't expect" and does not overclaim for every store. #1 is the safe fallback (deliverability 5).

---

## 4. Touchscreen ignores gloves or wet fingers

**Verified mechanism.** Phone and kiosk screens are capacitive: a grid under the glass senses the tiny electrical effect of a conductive fingertip touching it, and the software locates that spot. A normal glove insulates your finger from the glass so the grid never feels it. Water also conducts, so a drop or film gives the sensor a second path and it can register touches where there is moisture, or read your finger as smeared, hence ghost taps and ignored taps. Drying the finger and wiping the screen fixes it.
Sources: AIP Inside Science, "Why does water confuse my touch screen?" https://www.aip.org/inside-science/why-does-water-confuse-my-touch-screen [fetched; covers current flow into finger, water giving another route, touch registered where moisture is; does NOT mention gloves]; Elo support on water interfering with PCAP screens https://elosupport.elotouch.com/hc/en-us/articles/31651144959255-How-do-I-fix-water-causing-a-PCAP-screen-to-become-unresponsive [search]; Sony help page, drying fingertips [search].
**FLAGS:**
- The gloves part is general knowledge (insulating material does not interact with capacitive sensors), confirmed only by search summaries, not by the page I opened. Re-verify with the Elo page or a phone maker FAQ before scripting.
- Do not give a glove thickness number; none was verified.
- Do not claim "touch-screen gloves work because of silver thread" without a source (common knowledge, unverified here). Skip or check.
- Wet screens: say "can", behavior differs between phones. Phone "glove mode" (higher sensitivity) is unverified, skip.
- "Senses charge your finger pulls" is a simplification of "the finger changes the electric field at that spot". Keep to "senses your finger", avoid lessons in electricity (topic filter: pure physics is out).
- Do not tell viewers to soak their phone. Use "one drop".

| # | Mechanism | VO (words) | On-screen | Frame 0 (Prof Pixel acts) | S/G/Se/Sp/O | =25 | + / - |
|---|---|---|---|---|---|---|---|
| 1 | Viewer test | "Put one drop of water on your screen. Watch where it thinks you pressed." (14) | "One-drop test" | Prof Pixel sets a water bead on a giant phone, a ghost touch dot lights up elsewhere | 4/3/4/4/4 | 19 | + visible in seconds. - viewers hold a phone near water, and results vary by phone. |
| 2 | Lived oddity | "Why does your phone ignore your gloves but obey your bare finger?" (12) | "Why gloves fail on phones" | Prof Pixel in a huge mitten taps a phone in the snow, cut to a bare finger that lights it | 4/4/5/3/3 | 19 | + the winter moment everyone lived. - the answer is a short one, needs the hidden grid visual to carry it. |
| 3 | Curiosity gap | "Your phone doesn't feel pressure. It feels your finger." (9) | "It feels you, not your tap" | Prof Pixel as a tiny electrician pressing his ear to the glass, a grid glowing beneath | 3/4/3/4/4 | 18 | + counterintuitive. - risks sounding like a physics lesson. |
| 4 | "You" story | "It's raining. You swipe. The phone types things you never touched." (11) | "Rain types for you" | Prof Pixel under an umbrella, raindrops on his phone create random taps | 5/4/4/3/4 | 20 | + vivid and relatable, ties wet-finger failure to a lived mess. - "types things" must be shown as a real ghost-touch effect, not a joke. |

**Best: #4** (20/25), deliverability **4/5** (supported by AIP: water registers as touch where moisture is). Add the glove half as a second beat ("and gloves block it the opposite way") once the glove source is checked.

---

## 5. Automatic store doors

**Verified mechanism.** Automatic doors use more than one sensor. A motion/activation sensor above the door opens it when you move toward it. Separate presence sensors and safety beams hold or reopen the door when something is in its path. Under the US standard (ANSI/BHMA A156.10), presence sensors are required to detect a person at least 28 in (71 cm) tall standing still for 30 seconds (vendor summary of the 2017 edition [search]). Beams on sliding doors sit about 6-28 in (15-71 cm) and 45-55 in (114-140 cm) off the floor, and swinging doors use a swing-side sensor plus a beam; overhead sensors usually need a backup beam or sensor (BDC Network [fetched]). A patent notes motion-only sensors can miss slow-moving people near the door (US 4,967,083, https://patents.google.com/patent/US4967083 [search]).
Sources: BDC Network, "Standard adds safety measures for power doors" https://www.bdcnetwork.com/home/article/55143778/standard-adds-safety-measures-for-power-doors [fetched]; sensor vendor summary of A156.10 performance requirements https://cdn.shopify.com/s/files/1/1320/8633/files/79.0356.03.EN-ANSI-SENSOR-PERF-REQA-20220128-1.pdf [search]; Record presence sensors page https://www.recorddoors.com/ca/en/products/accessories/presence-sensors [search].
**FLAGS (important):**
- The premise "it can close on you if you stand still" is NOT supported for doors that follow the current standard: presence sensors and beams are there to prevent exactly that. It can happen with old, broken or misaligned doors. Do not tell viewers doors will close on them, and do not build the story on a door hurting someone.
- The 28 in / 30 s figures come from a vendor summary of the standard, not the standard itself. The 1999 edition text I saw is outdated. Check the current edition (or soften to "a standing adult").
- "Most have both sensors" is plausible for doors installed to code but I have no source for market share. Say "modern store doors".
- A fun true story is the opposite one: the door stays open for you even when you stop. Viewer test must be safe: no standing in a doorway while others need through, and never "run a door at speed".

| # | Mechanism | VO (words) | On-screen | Frame 0 (Prof Pixel acts) | S/G/Se/Sp/O | =25 | + / - |
|---|---|---|---|---|---|---|---|
| 1 | Hidden system | "That door opened before you touched anything. Then it waited for you." (12) | "Two sensors in one door" | Prof Pixel walks toward sliding doors, a faint cone above the doors tracks him, a thin beam glows at ankle height | 3/4/4/4/3 | 18 | + true to the standard, no safety claim to overreach. - flatter than the "closes on you" idea. |
| 2 | Viewer test | "Next store door, freeze in the doorway. It usually won't close." (11) | "Freeze in the doorway" | Prof Pixel frozen mid-step in an open door, a red beam at ankle height | 4/4/4/4/4 | 20 | + doing it proves the second sensor. - deliverability 3: older doors differ, and loitering in a doorway needs a safety caveat. |
| 3 | Framework | "Automatic doors have one sensor for walking and another for standing still." (11) | "Walking sensor. Standing sensor." | Prof Pixel splits the screen: left, a walking figure lights an overhead eye, right, a standing figure lights a floor beam | 3/3/3/5/3 | 17 | + tidy, shows the system. - reads like a lesson, low stop power. |
| 4 | Lived oddity | "Why does the store door ignore you when you creep up slowly?" (12) | "Why won't the door open?" | Prof Pixel tiptoes up to a closed door, nothing happens, he waves, it opens | 4/4/4/3/4 | 19 | + a real, relatable annoyance. - the only source is a patent line, and doors fail for many reasons (power, sensor angle, locked mode). |

**Best (gate-passing): #1** (18/25), deliverability **4/5**, true to the standard and needs no overclaim. #2 is the strongest hook (20/25) but deliverability 3 as written; it passes the gate only if we confirm the 28 in / 30 s rule from the current standard and add "modern store doors" in the VO. #4 deliverability 2.

---

## Summary table

| Topic | Best hook (VO) | Score | Deliverability | Main flag |
|---|---|---|---|---|
| 1 Microwave vs Wi-Fi | #2 "You're mid-call. Someone starts the microwave. Your picture can freeze." | 19 | 4 | effect varies by oven/router; use "can" |
| 2 Crosswalk button | #2 "You press the button. Sometimes the light was already going to change." | 19 | 4 | 2004 NYC data is old; night claim is inference; no-light does not mean dead button |
| 3 Self-checkout | #4 "Why does self-checkout panic when you bring your own bag?" | 20 | 4 | tolerance not public; some stores use cameras; close to the T-shirt ref topic |
| 4 Touchscreen | #4 "It's raining. You swipe. The phone types things you never touched." | 20 | 4 | glove claim only search-confirmed; stay out of physics lecture |
| 5 Automatic doors | #1 "That door opened before you touched anything. Then it waited for you." | 18 | 4 | "closes on you" premise is wrong for compliant doors |

Recommendation: 3 and 4 have the highest scores and cleanest facts; 1 and 2 are safe; 5 needs the reframe. Nothing is produced. Waiting for Demir's OK on topics and hooks.

## Opus review (2026-12-05 evening)
Ranking for Demir:
1. **Self-checkout** (hook: "The bagging area is a scale. It knows what each item should weigh.", 19/25, deliverability 5). Most lived, cleanest mechanism, patent-backed. Use the "own bag" line only as a beat, not the hook (forum-grade source).
2. **Microwave vs Wi-Fi** ("You're mid-call. Someone starts the microwave. Your picture can freeze.", 19/25, deliv 4). Ends with a real fix (5 GHz). Keep "can".
3. **Touchscreen in rain/gloves** ("It's raining. You swipe. The phone types things you never touched.", 20/25, deliv 4). Glove claim must be re-sourced before scripting.
4. Crosswalk button: hold. Second "fake button" right after 019, and the key number is from 2004.
5. Automatic doors: drop as framed (premise wrong). Only revisit as a "freeze in the doorway" test after checking ANSI A156.10.
