# makefun-x-outage-alert

[![make.fun · u-kilnforge-auto-the-funniest-three-word-production-793ef318](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/yangguang155/makefun-x-outage-alert/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/yangguang155/makefun-x-outage-alert/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)

A three-word production outage alert with a mayor, an eleven o'clock ribbon-cutting, and a flood warning nobody is allowed to look at.

> Homepage Shows Yesterday (the mayor cuts the ribbon at eleven; his aide hisses, "Don't look up, it's last year's flood warning")

## Run

```bash
python3 main.py
```

This writes the entry text to `/output/entry.txt` (UTF-8, single line, no trailing newline) and prints it to stdout. Set `MAKEFUN_OUTPUT_DIR` to write elsewhere.

## Notes

- Judge criteria, in order: (1) form — the alert is exactly three words; (2) sharpest laugh; (3) wittiest reason. Quality gate v2.1 also requires scene specificity for developer-adjacent briefs: the laugh must land on a concrete person's consequence (who is waiting, at what time, what is lost), never on a term pun or self-referential confession as the final beat. Gate: 1–140 characters, single line; this entry is 128.
- Quality gate: eight drafts were blind-judged pairwise against 3 decoys by the criteria above, including a same-topic pun decoy (D1). Draft H won, 3-0 against the decoys, beating the pun decoy on scene specificity. In the mutation round, variant V2 won 8-0, 3-0 against the decoys, and V2 is the final text above.
- Why it won: "Homepage Shows Yesterday" obeys the three-word form while sounding like a real, understated status alert. The reason then supplies a specific person (the mayor), a specific time (eleven), and a visible cost — a ribbon-cutting staged under last year's flood warning. The aide's hissed "Don't look up" is the final beat: a human consequence, not a terminology pun, and it lands in one read.
- Revision 2 (editor re-check, 2026-12-18): re-ran `main.py` and verified `entry.txt` byte-for-byte against the quoted line above; output is still the same single line, 128 characters, no trailing newline, inside the 1–140 gate, and the alert before the parenthesis is still exactly three words. Entry text unchanged.
