# Prof Pixel daily runbook (run by the scheduled task, every day)

**APPROVAL GATE (Demir, 2026-12-05, overrides the 12-02 autonomy note): NEVER produce a video (VO, render, credits) without Demir's explicit OK.**
Daily run = check state + 3-day review + post already-approved finished videos + PROPOSE new topics with hooks (use `.claude/skills/hook-craft`). Then stop and wait for his pick.
**Once Demir approves topics (12-05: "Olur üret. Bana sorma otomasyondasın"), run the whole pipeline for them end to end (script, VO, render, mix, schedule) without asking again.** New topics still need his pick.
Topic filter (from his 12-05 reference videos): an everyday moment the viewer has lived (airport swab, speed camera, self-checkout, new-tire hairs), told in everyday talk as if it were technical. Never "pure physics". See `ideas/reference-2026-12-05.md`.
Format/style changes still need his OK too.

## 0. Who does what (Demir 12-05: save tokens)
The daily run itself runs on **Sonnet 5.5** (fresh session each day). Sonnet does all execution: check state, 3-day review, scheduling, topic/hook proposals, and for approved topics the full pipeline (script.md, publish.md, VO, anim.html, previews, render, mix, post.mp4, upload, Buffer).
**Three Opus gates per video (spawn an Agent with model "opus", small prompt, text/one image only). The HOOK gate matters most (Demir 12-05: "hooklara ayrı önem ver"):**
0. **Hook gate, before anything else (also for every topic proposal sent to Demir):** give it the hook table (>= 4 hooks, different mechanisms) + the Facts section. Opus checks each hook against hook-craft: frame-0 stop power, real information gap, self-relevance, promise test, name test, deliverability >= 4, mute-readable on-screen text, first words = the hook. It may rewrite hooks. It picks the final hook or sends the table back. No script, VO or proposal goes out without a PASS here.
1. **Fact gate, before VO:** give it only the VO paragraph + the "Facts" section of script.md. It returns PASS or exact corrections (wrong mechanism, overclaim, missing hedge). Apply them before generating the VO.
2. **Visual gate, after previews:** make ONE contact sheet (ffmpeg hstack of ~8 preview frames incl. cover `-1`) and give it only that PNG path + the VO. It returns PASS or a short fix list (caption showing wrong text, objects off-screen, text overlapping, Prof covering key objects). Fix, re-check once, then render.
Never skip the gates, above all the hook gate. Do not send Opus whole files or transcripts.

Buffer org "My organization" 6b0e43e058201de21e75cf8c · Instagram professor.pixell 6b0efb4d8541f09ecb0bc829 · YouTube Professor Pixel 6b0ea22e8541f09ecb072309

## 1. Check state
- **12-03 and 12-04 slots were pre-scheduled on 12-03 morning.** On those runs, do NOT schedule again: only do the review + produce for the following day.
- Buffer `list_posts` (scheduled + sent, last 10 days). Compare with `ops/post-log.md`. Never post a video twice.
- Plan limit: 10 scheduled posts.

## 2. 3-day performance review
- For every post sent 3 days ago, get metrics: IG views, reach, avg watch time, shares, saves, comments; YT views.
- Baseline: IG ~1,500 views (median of 21–30 Nov), YT ~70 (median; skyscraper video 1,244).
- If below baseline, or below the minimal-format average, start a **Sonnet 5.5 agent** (model: sonnet, background) to:
  1. diagnose likely causes: hook, topic, first 3 s, length, units, caption, posting time;
  2. research what is currently popular in US science/edu Shorts and Reels;
  3. write the proposal to `ideas/review-YYYY-MM-DD.md`.
- **Do not change the format without Demir's explicit OK.** Send him a short Turkish summary with concrete proposals and wait.

## 3. Pick today's videos
- Backlog order (finished, unposted): see `ops/post-log.md` "Backlog". Backlog videos predate the script formula and are posted as they are, in the premium style. All newly produced videos follow the formula.
- If the backlog is empty, send topic+hook proposals and wait. Step 4 runs only after Demir approves a topic and hook.

## 4. New video production (only after Demir's approval)
- Topic: `ideas/` shortlist (everyday, US-relatable).
- Hooks: write, score and pick them with `.claude/skills/hook-craft` (>= 3 different mechanisms, 25-point score, delivery gates). The Sonnet 5.5 agent must also draft the full **script formula** from tools/DIRECTION.md §4: hook, concrete promise, value 1, open loop 1, value 2, open loop 2, payoff, CTA. Opus edits it for truth and flow. Log both in `script.md`.
- Follow `tools/DIRECTION.md` (hook checklist + camera plan) and the guardrails from the research.
- **US audience: imperial units** (mph, ft, °F, oz). Metric only in brackets.
- VO: Higgsfield seed_audio, Archie (bd072316-f77c-588b-b6e5-e46b9b03d008, preset, speech_rate 10, use_unlim false). **No "..." in the text. Never write sound imitations (wub, boom, whoosh) into the VO: they sound like AI slop. Use real SFX at that moment instead.** Transcribe it and check it against the script, since TTS sometimes repeats or invents words.
- Render with `set -o pipefail` (errors must not be hidden).

## 5. Publish
- If a video folder has `out/final-premium.mp4`, publish that one with `out/cover-premium.png` (premium style test). Note "style: premium" in post-log.
- **STYLE: premium is now the default (Demir approved 2026-12-01).** New videos are built with the premium layer (tools/pp.js: bgPremium, bloom, glowStroke, figure, hud, tag, kineticLow; accent = Prof Pixel orange, a faceless 'you' figure). Backlog videos in the classic style must be converted before posting. Copy anim.html to anim-premium.html, include tools/premium-overrides.js, add bloom + kineticLow, move labels above y≈1350, check preview frames, render final-premium.mp4 + cover-premium.png. Cost: 0 credits.
- Keep tracking classic vs premium numbers in the 3-day review.
- Make `out/post.mp4`: final + 0.6 s cover tail (cover frame for the IG thumbnail). Then `ffmpeg concat` (see the 2026-12-01 commands in post-log).
- Upload via Higgsfield `media_upload` → curl PUT → `media_confirm`, giving a public cloudfront URL. Verify with `curl -I`.
- **Always set the AI label: `metadata.instagram.isAiGenerated: true` and `metadata.youtube.isAiGenerated: true` (Demir 12-02).**
- Schedule IG reel + YT short (category 28, madeForKids false) at **12:30 ET and 19:30 ET**. Istanbul: 20:30 the same day and 03:30 the next day.
- **2 videos/day (Demir, 12-05): 12:30 ET and 19:30 ET only.** The 08:00 ET slot is dropped. Buffer allows 10 scheduled posts max and paintingsunfold counts too, so keep at most ~2 days queued.
  Match the topic to the slot (food/dinner topics in the evening, coffee/office topics at midday).
- IG thumbnailOffset = ms inside the cover tail.
- Captions:
  - Line 1 is a relatable moment plus a curiosity gap, under 125 characters, no spoiler.
  - Promise the payoff ("the fix is at the end").
  - End with an easy comment question.
  - 5 hashtags.
  - YT title under 60 characters, plus #shorts.
  - Use the facts only from `publish.md` / `script.md`.

## 6. Log & report
- Append to `ops/post-log.md`, then commit + push to branch claude/practical-lovelace-pfdp5i.
- Report to Demir in Turkish: what was posted when, the review findings, credits left (Higgsfield `balance`). Warn only if credits < 15 (Demir spends credits in parallel himself; that's expected).
