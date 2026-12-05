---
name: copy-polish
description: Lint and clean script/VO/caption text for AI tells, slop words, onomatopoeia, metric-only units and "stay till the end". Use on every script.md VO and caption before approval.
---
# copy-polish

```
python3 tools/slop_lint.py videos/NNN-name/script.md [publish.md ...]
```
Exit 1 if any finding. Findings are printed as `line: rule: text`.

Rules checked: slop words/phrases; AI tells (em dash, "it's not just X, it's Y", "Imagine a world", "Let's dive"); onomatopoeia in VO (wub, boom, whoosh... use real SFX instead); metric without imperial (km, kg, m/s, °C, cm... need mph/ft/lb/°F/in); "stay till the end" style promises; "..." in VO.

Manual pass after the lint:
- Everyday words first; technical name only after the viewer gets it.
- Read the VO aloud: contractions, short sentences, one idea each.
- Caption line 1: lived moment + gap, < 125 chars, no spoiler. 5 hashtags. YT title < 60 chars + #shorts.
- Facts only from script.md/publish.md. No virality claims.
- Metric may appear in brackets only.
Lint passing does not make copy good; it only removes known tells. Fix by rewriting, not by swapping synonyms.
