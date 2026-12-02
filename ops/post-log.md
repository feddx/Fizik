# Post log

| Date (posted) | Slot (ET) | Video | IG post id | YT post id | Notes |
|---|---|---|---|---|---|
| 2026-11-29 | – | #005 coin (minimal) | (posted by Demir) | (posted by Demir) | IG 887 views @12/01 |
| 2026-11-30 | – | #004 elevator (minimal) | (posted by Demir) | (posted by Demir) | IG 1,175 views @12/01 |
| 2026-12-01 | 12:30 | #008 coffee | 6b0efce01a963de047feba99 | 6b0efce31a963de047febf4d | review on 12-04 |
| 2026-12-01 | 19:30 | #010 ketchup | 6b0efce918914b53232afbcd | 6b0efcedc40959aa1d782869 | review on 12-04 |

## Backlog (finished, not posted), in order
1. #009 spaghetti: **post the PREMIUM version** (out/final-premium.mp4 + out/cover-premium.png). This is the A/B style test against the coffee/ketchup classic style.
2. **#013 window wub-wub (premium + formula, ready: out/final.mp4 + out/cover.png): post in today's 19:30 ET slot (2026-12-02)**
3. #012 cord knots (metres → add feet in the caption: 0.46 m ≈ 1.5 ft)
4. #011 tea leaves (mm/Pa only, fine)
5. #003 paper → Moon (metric distances; add miles in the caption)
6. #006 butter toast (75 cm / 3 m in the VO; caption ≈ 2.5 ft / 10 ft)
Not posting: #001/#002 brick (old format, same topics already posted).

## Cover-tail command
ffmpeg -loop 1 -t 0.6 -i out/cover.png -f lavfi -t 0.6 -i anullsrc=r=48000:cl=stereo -vf "scale=1080:1920,fps=30,format=yuv420p" -c:v libx264 -crf 18 -c:a aac -shortest out/cover-tail.mp4
ffmpeg -i out/final.mp4 -i out/cover-tail.mp4 -filter_complex "[0:v]scale=1080:1920,fps=30,format=yuv420p[v0];[1:v]fps=30,format=yuv420p[v1];[0:a]aresample=48000[a0];[1:a]aresample=48000[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]" -map "[v]" -map "[a]" -c:v libx264 -crf 19 -c:a aac -b:a 192k -movflags +faststart out/post.mp4
