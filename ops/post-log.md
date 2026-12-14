# Post log

| Date (posted) | Slot (ET) | Video | IG post id | YT post id | Notes |
|---|---|---|---|---|---|
| 2026-11-29 | – | #005 coin (minimal) | (posted by Demir) | (posted by Demir) | IG 887 views @12/01 |
| 2026-11-30 | – | #004 elevator (minimal) | (posted by Demir) | (posted by Demir) | IG 1,175 views @12/01 |
| 2026-12-01 | 12:30 | #008 coffee | 6b0efce01a963de047feba99 | 6b0efce31a963de047febf4d | review on 12-04 |
| 2026-12-01 | 19:30 | #010 ketchup | 6b0efce918914b53232afbcd | 6b0efcedc40959aa1d782869 | review on 12-04 |
| 2026-12-02 | 12:30 | #009 spaghetti (style: premium) | 6b10443b2d7a230724dc21f1 | 6b1045d843573da7da53c46a | review on 12-05 |
| 2026-12-02 | 19:30 | #013 window wub (premium + formula) | 6b1045e943573da7da53cda3 | 6b1049358ed48685f8412359 | review on 12-05 |
| 2026-12-03 | 12:30 | #012 cord knots (premium, AI label) | 6b10e808d3dcc50e9510f109 | 6b10e80b29c7a3183cc8a240 | review on 12-06 |
| 2026-12-03 | 19:30 | #011 tea leaves (premium, AI label) | 6b10e80ff0f85dd52c51b316 | 6b10e813f0f85dd52c51b3be | review on 12-06 |
| 2026-12-04 | 12:30 | #007 seatbelt (premium + x-ray + formula, AI label) | 6b10e9baf2ff418fa8a9452d | 6b10ea6ef0f85dd52c52f696 | review on 12-07 |
| 2026-12-04 | 19:30 | #006 butter toast (premium, AI label) | 6b10ea726393f7b525da3cfe | 6b10ea75f2ff418fa8a9afa5 | review on 12-07 |
| 2026-12-05 | 12:30 | #014 microwave (premium + x-ray + formula, AI label) | 6b13f2141a3bc28f858e70a3 | 6b13f2188376aa575d3cb536 | review on 12-08 |
| 2026-12-05 | 19:30 | #016 phantom traffic jam (premium + formula, AI label) | 6b13f699c85efce53b01bfdb | 6b13f6c21761efaf00280755 | review on 12-08 |
| 2026-12-06 | 12:30 | #015 hot parked car (premium + formula, AI label; moved from 12-05 08:00) | 6b13f456c85efce53b00a97b | 6b13f45a1761efaf0026eff8 | review on 12-09 |
| 2026-12-06 | 19:30 | #018 store alarm (Prof acts, AI label) | 6b14010d4720f928013a6a36 | 6b14011124addd1d949e6224 | review on 12-09 |
| 2026-12-07 | 12:30 | #017 key under chin (Prof acts, AI label) | 6b144e028f3fff7d72725c25 | 6b144ee1917a597feb422ee8 | review on 12-10 |

## Backlog (finished, not posted), in order
1. #003 paper → Moon (old non-pp.js anim; needs a manual premium port; miles in caption)
**Backlog is below 4. Do NOT produce: send Demir topic + hook proposals and wait for his approval (rule 12-05).**
Note: Buffer also holds another channel's posts (paintingsunfold IG). Count them toward the 10-scheduled limit.
Not posting: #001/#002 brick (old format, same topics already posted).

## Cover-tail command
ffmpeg -loop 1 -t 0.6 -i out/cover.png -f lavfi -t 0.6 -i anullsrc=r=48000:cl=stereo -vf "scale=1080:1920,fps=30,format=yuv420p" -c:v libx264 -crf 18 -c:a aac -shortest out/cover-tail.mp4
ffmpeg -i out/final.mp4 -i out/cover-tail.mp4 -filter_complex "[0:v]scale=1080:1920,fps=30,format=yuv420p[v0];[1:v]fps=30,format=yuv420p[v1];[0:a]aresample=48000[a0];[1:a]aresample=48000[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]" -map "[v]" -map "[a]" -c:v libx264 -crf 19 -c:a aac -b:a 192k -movflags +faststart out/post.mp4

## 12-05 review (IG, ~3 days; YT in brackets)
- coffee 1,246 views, avg watch 12.6 s [YT 96] · ketchup 448, avg 46.8 s [YT 1,102]
- spaghetti (premium) 1,698, avg 19.8 s [YT 2] · window wub (premium+formula) 1,827, avg 23 s, 3 shares, 4 saves [YT 1]
- early: cord 554, avg 7.0 s (abstract hook failed) · tea 150, avg 11 s
- Verdict: premium+formula beats the baseline (887–1,246) → no format change. YT: every short since 12-02 sits at 0–2 views → flagged to Demir (check YT Studio).

Note (2026-12-05): from the next posted video on, each row also records `mechanism | hook score | avg watch | completion` (see `.claude/skills/perf-review`).

## 2026-12-05 (afternoon): Prof Pixel acts (Demir approved B, C, D, A + role)
- New `tools/actor.js` (posable, lip-synced full-body Prof Pixel) + `tools/mixlib.py`.
- Produced (not scheduled yet, waiting for Demir's OK after he watches): 017-key-chin (39.8 s), 018-store-alarm (44.2 s), 019-elevator-button (40.2 s), 020-gas-pump (39.6 s). Hooks via hook-craft; VO Higgsfield (4 VOs).
- 014/015/016 re-rendered with the presenter mode (lip-sync + gestures instead of the static corner Prof). Buffer posts updated to the new URLs (015 127d3582…, 014 2ea3d5d0…, 016 7cdb1970…), same times and captions.

## 2026-12-05: 2 videos/day (Demir)
- 08:00 ET slot dropped. 015 moved to 12-06 12:30 ET; 018 scheduled 12-06 19:30 ET. Buffer now at 10/10 (incl. paintingsunfold).
- Queue, approved and ready, schedule as slots free: 12-07 12:30 #017 key-chin, 12-07 19:30 #019 elevator, 12-08 12:30 #020 gas pump. Then backlog is empty → propose topics to Demir.
- 12-05: Demir OK'd caption move → `CAP_Y = 1300` in pp.js + dark outline on kineticLow (readable over Prof's coat). Applies to all renders from now on. Already-rendered 014–020 still have y=1500.
- 12-05 evening run: Buffer 10/10 (nothing to add; 017/019/020 queued). Review of 12-02 posts already done this morning. Higgsfield 88.27 credits. New proposals (Sonnet draft + Opus review): `ideas/proposals-2026-12-05-evening.md`. Waiting for Demir's pick.

## 2026-12-05 evening: Demir approved 021–023 ("Olur üret. Bana sorma otomasyondasın")
- Produced: 021-self-checkout (45.5 s), 022-microwave-wifi (34.8 s), 023-rain-touchscreen (32.2 s). Sonnet scripts, Opus VO edit (021 mechanism fixed: unscanned weight, not 'tote adds weight'), 3 VOs Higgsfield (one failed job retried).
- Scheduled #017 for 12-07 12:30 ET (Buffer 9/10).
- Queue, schedule as slots free (daily run does this): 12-07 19:30 #019 · 12-08 12:30 #020 · 12-08 19:30 #021 · 12-09 12:30 #022 (lunch topic) · 12-09 19:30 #023. All have publish.md.
- 12-05: Daily task moved to Sonnet: new scheduled task trig_01AuTz11Q9LdPwoBBYrb7DeG (fresh session per day, 19:13 Istanbul, model sonnet-5-5). Old session-bound task trig_01CMvdT8n982vqeggkUPUYNo stays disabled. Opus only as two gates per video (DAILY §0). NOTE: the new task has no Buffer/Higgsfield connectors yet; Demir must add them in the claude.ai scheduled-task settings.

## 2026-12-06: #024 marching-bridge (Demir's own topic)
- Side view failed the visual gate and Demir's review (bridge unclear, Profs overlapping) → rebuilt as a 3/4 overhead scene (Sonnet build, Opus visual gate PASS). post.mp4 57.4 s, publish.md ready.
- Queue after #023: 12-10 12:30 #024.

## 2026-12-06: #025 zipper-merge (Demir: "bu tarzda bir video daha, konuyu kendin bul")
- Topic chosen by Opus (MnDOT zipper merge, up to 40% shorter backup). Opus hook gate PASS 22/25, Opus VO + facts, Sonnet build in the #024 overhead style, Opus visual gate (1 fix round: full ground, zoom, 40% timing). post.mp4 61.2 s, publish.md ready.
- Queue: 12-10 19:30 #025.

## 2026-12-06 late: #026–#028
- Demir sent the Volume "top TikTok hook formats" list; Opus picked "If You [Situation], Know This" (9.6x, 556 breakout posts, works with VO). #026 bridge-ice (42.9 s) and #027 checkout-line (36.5 s) use it. #028 hiking-volcano (Mount St. Helens) uses Demir's own hook (Opus-edited: dropped "like a volcano").
- All: Opus hook gate PASS, Opus VO + facts (MnDOT/USGS sources in script.md), Sonnet build in the overhead style, Opus visual gate (027: 1 fix round; 028: 2 rounds).
- Higgsfield ran out of credits mid-run (2.55 left); spend outside this session: 2x Seedance 2.0 (25 cr) 12-05 22:10Z, ElevenLabs Music, GPT Image. Demir topped up.
- Queue after #025: 12-11 12:30 #026 · 12-11 19:30 #027 · 12-12 12:30 #028.

## 2026-12-07: Buffer scheduled (Demir: 7 slots open, 3 IG + 3 YT)
| # | Due (TR) | IG post | YT post |
|---|---|---|---|
| 019 elevator-button | 12-08 03:30 (12-07 19:30 ET) | 6b167c1a7a1542a24fdce63e | 6b167c276f5b46a2efe5c27d |
| 020 gas-pump | 12-08 20:30 (12-08 12:30 ET) | 6b167c2be5ee3b2311923d1c | 6b167c3c540dacba0d77d8f4 |
| 021 self-checkout | 12-09 03:30 (12-08 19:30 ET) | 6b167c40e5ee3b23119242a7 | 6b167c457a1542a24fdcf61f |
- Still unscheduled, in order: 022, 023, 024, 025, 026, 027, 028 (next slot 12-09 20:30 TR).

## 2026-12-08: #029–#030 arms-race format test (Demir: "2 video dene")
- New format, copied from the 2 reference videos Demir sent: an escalation ladder ("If you X" → "So you…" → "He beats it…" → "one last thing" → caught), a masked Pixel crook, and a defense-ladder HUD. Run is 65–68 s, longer than our usual ~40 s.
- #029 fake-money (post 68.1 s): hook gate PASS 21/25, facts from uscurrency.gov, visual gate passed after 1 fix round.
- #030 car-theft (post 65.4 s): hook gate PASS 22/25, visual gate passed after 1 fix round.
- Queue after #028: 12-12 19:30 #029 · 12-13 12:30 #030. These need a 3-day review against the ~40 s videos before the format becomes standard.

## 2026-12-09: Buffer scheduled (Demir: 8 slots open)
| # | Due (TR) | IG post | YT post |
|---|---|---|---|
| 022 microwave-wifi | 12-09 20:30 | 6b19870752d22497322e93e3 | 6b1987169b9930a705e641b7 |
| 023 rain-touchscreen | 12-10 03:30 | 6b19871a9b9930a705e6439c | 6b19871d52d22497322e9d89 |
| 024 marching-bridge | 12-10 20:30 | 6b1987222af99b9ca12b9e23 | 6b1987250a32f4c1c04d16a9 |
| 025 zipper-merge | 12-11 03:30 | 6b1987282a3f188b7ab6445f | 6b19872cfcd5fad71f16710a |
- Buffer upload_asset refused (connector needs more permissions); videos went via Higgsfield cloudfront URL as before.
- Still unscheduled, in order: 026, 027, 028, 029, 030 (next slot 12-11 20:30 TR).

## 2026-12-11: Buffer scheduled (Demir: today 20:30 + tomorrow 03:30)
| # | Due (TR) | IG post | YT post |
|---|---|---|---|
| 026 bridge-ice | 12-11 20:30 | 6b1be0077b7f7683b5f9e911 | 6b1be00a829a22c579acf328 |
| 027 checkout-line | 12-12 03:30 | 6b1be00e94a7ff696d741d83 | 6b1be0127b7f7683b5f9ecb9 |
- Still unscheduled: 028, 029, 030 (029/030 wait for Demir's OK on the new format).

## 2026-12-12: Buffer scheduled (Demir: "Üçünü de yükle", approves 029/030 format test)
| # | Due (TR) | IG post | YT post |
|---|---|---|---|
| 028 hiking-volcano | 12-12 20:30 | 6b1d6702eb81417f371828a1 | 6b1d670b669944ad5fdfbb85 |
| 029 fake-money | 12-13 03:30 | 6b1d6717bc9ba00e32734d3c | 6b1d671aeb81417f37182bc4 |
| 030 car-theft | 12-13 20:30 | 6b1d6721f30f22d706d391a7 | 6b1d6761eb81417f371839c1 |
- Backlog now empty. 3-day review for 029/030 vs the ~40 s videos: 12-16.

## 2026-12-13: #031-035 (Demir: 3 videos from the stats review; then "not all cars, spread over the week, 2 non-car topics")
One video a day at 03:30 TR (19:30 ET, the better YT slot), car and non-car alternating.
| # | Due (TR) | IG post | YT post |
|---|---|---|---|
| 034 wash-chicken | 12-14 03:30 | 6b1eb31374fb1334095b60d9 | 6b1eb3684e5641fbcccc0cd7 |
| 031 left-turn-wheels | 12-15 03:30 | 6b1eb06a2efac0defc226359 | 6b1eb0702efac0defc226370 |
| 035 nosebleed | 12-16 03:30 | 6b1eb08a74fb1334095a9b0f | 6b1eb17c4e5641fbcccb4ef1 |
| 032 ten-and-two | 12-17 03:30 | 6b1ede9a57640054289208a1 | 6b1f69e2409ff95798ad051c |
| 033 pump-brakes | 12-18 03:30 | 6b2038ebb3d2327382a1dfba | 6b203a806fb927f696eb1ef6 |
- All five: Opus hook gate, fact gate and visual gate passed (031/033/034/035 after one fix round each).
