---
name: hook-craft
description: Write, score and pick the hook for a Prof Pixel video (3+ different hooks, 25-point score, delivery gates). Use before any script.md and whenever proposing topics to Demir.
---
# hook-craft

A hook is a promise the video must keep. Scores guide choice; they do not predict views. Never claim a hook "will go viral".

## 0. Topic filter (all 3, else reject)
1. A moment a US adult has lived. 2. A "how did it know / why does it do that" gap. 3. A hidden system showable in <45 s. "Pure physics" is out. Source: `ideas/reference-2026-12-05.md`.

## 1. Top-priority hook types (from the 12-05 references)
viewer test (do it now) · "you" story (put them in a scene, then the twist) · hidden intent ("on purpose") · lived oddity ("why does X?") · myth flip (their own trick debunked). Prefer these; the 10 mechanisms in `references/patterns.md` widen the set.

## 2. Process
1. Write >= 3 hooks per video, each a different mechanism (not rewordings). Per hook:
   - VO line (everyday words, imperial units, no onomatopoeia)
   - On-screen text (<= 6 words, readable on mute)
   - Frame-0 visual (motion on the subject)
   - Mechanism name
2. Score 0-5 each: stop power · information gap · self-relevance · specificity · originality. Max 25.
   Name test: swap in another channel's name; if the hook still fits, originality <= 2.
   Promise test: "if I keep watching, what do I get?" No answer = not a hook.
3. One strength + one weakness per hook, one line each.
4. Pick the best, then run the gates. A hook failing a gate is fixed or dropped, whatever its score.

## 3. Gates
- Deliverability >= 4: the video truly pays it off; no clickbait, no fake loop. Check physics/facts in script.md.
- Mute-readable: on-screen text alone carries the question/claim.
- Visual and VO say the same thing on the same frame (first visual, first word, first SFX together).
- First word starts <= 0.5 s (check with `python3 tools/beatcheck.py`).
- Hook's last frame continues into scene 1 (DIRECTION.md §1).

## 3b. Opus hook gate (mandatory)
When a Sonnet session wrote the hooks, an Opus agent must review the table (gates above, may rewrite) and give PASS before the script or proposal continues. See ops/DAILY.md §0.

## 4. Output block (paste into script.md)
```
## Hook
| # | Mechanism | VO | On-screen | Frame 0 | Stop | Gap | Self | Spec | Orig | =25 | + / - |
Chosen: #N (score, deliverability X/5)
Gates: [ ] deliverability>=4 [ ] mute [ ] visual=VO same frame [ ] first word<=0.5s [ ] continuous exit
Why chosen / what changed:
```
Then the full script formula (DIRECTION.md §4). Proposals go to Demir for OK before anything is produced.
