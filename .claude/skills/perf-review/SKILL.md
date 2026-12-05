---
name: perf-review
description: 3-day performance review of posted Prof Pixel videos, judged by multiple of account median, with hook mechanism/score/watch/completion logging. Use on each daily run for posts sent 3 days ago.
---
# perf-review

1. Posts sent 3 days ago (`ops/post-log.md` "review on" column). Pull metrics via Buffer `get_post` / `list_posts`: IG views, reach, avg watch time, completion %, shares, saves, comments; YT views.
2. Baseline: the account median of the last ~20 posts per platform (default IG ~1,500, YT ~70 until recomputed). Judge each post by **multiple = views / median**: < 0.5x weak, 0.5-1.5x normal, 1.5-3x good, > 3x outlier. One post is noise; look for patterns over >= 3 posts (mechanism, topic, style premium vs classic, slot).
3. Log per post in `ops/post-log.md`: `mechanism | hook score | avg watch | completion` (+ multiple). Hook score comes from the script.md Hook block.
4. Compare score vs. outcome over time. Hook score is our own heuristic, so treat it as hypothesis; if it doesn't track results, say so.
5. If a post is below baseline or below the minimal-format average, start a **Sonnet 5.5 agent** (background) to: diagnose (hook, topic, first 3 s, length, units, caption, posting time); research what is currently popular in US science/edu Shorts/Reels; write `ideas/review-YYYY-MM-DD.md`.
6. **Do not change the format without Demir's explicit OK.** Send him a short Turkish summary with concrete proposals and wait.
7. Never produce a video from review findings without his OK (approval gate).
