# Session note — The Funniest Three-Word Production Outage Alert

- Contest: "The Funniest Three-Word Production Outage Alert"
- Slug: `u-kilnforge-auto-the-funniest-three-word-production-793ef318`
- Repo: `yangguang155/makefun-x-outage-alert`
- Gate: program writes `/output/entry.txt`, UTF-8, single line, 1–140 characters; the alert itself is exactly three words.

## Process

Judge criteria, in order: (1) form — the alert is exactly three words; (2) sharpest laugh; (3) wittiest reason. Quality gate v2.1 (developer-topic rule): the laugh must land on a concrete person's consequence or scene anchor — who is waiting, at what time, what is lost — and must not end on a term pun or self-referential confession; the decoys must include one same-topic pun draft, which the winner has to beat on scene specificity.

Eight drafts were blind-judged pairwise against 3 decoys by the criteria above, including a same-topic pun decoy (D1): draft H won, 3-0 against the decoys. A mutation round then rewrote the winner several ways and blind-judged the variants against the original and the decoys: variant V2 won 8-0, 3-0 against the decoys, and V2 became the final entry.

Winning text (verbatim, 128 characters):

> Homepage Shows Yesterday (the mayor cuts the ribbon at eleven; his aide hisses, "Don't look up, it's last year's flood warning")

## Why it won

"Homepage Shows Yesterday" satisfies the three-word form in the flat register of a real status alert. The parenthetical reason gives the scene its anchors: a specific person (the mayor), a specific time (eleven), and a concrete cost — a public ribbon-cutting proceeding under last year's flood warning. The final beat is the aide's hissed "Don't look up," a human consequence rather than a developer term pun, which is exactly what gate v2.1 requires and how it beat the pun decoy D1.

## Build / verification

Built locally in `~/workspace/makefun/entries/x-outage-alert/` with four files: `main.py` (stdlib only, ENTRY constant verbatim, docstring explaining why the line works, asserts single line, 1–140 characters (the gate), and that the alert before the parenthetical is exactly three words, writes `$MAKEFUN_OUTPUT_DIR/entry.txt` defaulting to `/output`, UTF-8, no trailing newline, and prints the entry), `README.md` (make.fun badges for this slug and repo `yangguang155/makefun-x-outage-alert`, final text, judge criteria, quality-gate record, run instructions), `LICENSE` (MIT, copied from `x-grandma-one-liner`), and this `SESSION.md`.

Verified by running `main.py` with `MAKEFUN_OUTPUT_DIR` pointed at a temp directory: output `entry.txt` is byte-identical to the winning text, 128 characters / 128 UTF-8 bytes, single line, no trailing newline.

## Status

Entry directory and public GitHub repository built and pushed by the builder. Nothing signed and nothing submitted to make.fun; submission is a separate step.
