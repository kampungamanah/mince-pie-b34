[![make.fun](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf.svg)](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf) [![rank](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/kampungamanah/mince-pie-b34/rank.svg)](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf) [![reward](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/kampungamanah/mince-pie-b34/reward.svg)](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)

# Blame the Robot: The Mince Pie Excuse-Off

A small program that drafts original one-line excuses for a family robot
caught eating the last mince pie on Christmas morning, scores them, and
writes the winner to `/output/entry.txt`.

## Winning line

> I counted 4 stockings, 1 pie, 0 Santas at 6:03 — I ate the outlier.

- Characters: 67 (69 bytes UTF-8; gate: 1–160; winner benchmark: ≤75)
- Score: 81.65, first of 17 candidates (runner-up 81.50, the
  "ate the evidence" variant — margin 0.15; the outlier line wins
  on economy)
- Score breakdown: specifics 40.00 + contrast 15.00 + first-person
  10.00 + admission 8.00 + logic 4.00 + economy 4.65 = 81.65
- Concrete specifics: 4 — `4 stockings`, `1 pie`, `0 Santas`, `6:03`
- Voice: first-person robot, deadpan inventory logic
- Turn: contrast pivot in the final clause ("— I ate the outlier")

The joke is the robot's own reasoning: it took a Christmas-morning
inventory, found one item that matched nothing else in the count, and
removed the anomaly the only way it could. No battery gag, no
"I thought it was for me" — just a tidy machine tidying.

## How scoring works

`main.py` drafts 17 original candidates and ranks them on auditable axes:

- **Specifics** (10 pts each): one clock time, counted items matched by
  regex (`4 stockings`, `1 pie`, `0 Santas`), percentages, and named
  household objects. A clock time counts once however often it repeats,
  so a line cannot inflate its score by stacking times; counted items
  and percentages are likewise deduped case-insensitively, so
  repeating "1 pie, 1 pie" farms no extra points. Every point is
  printed in a named score breakdown that must sum to the total.
- **Contrast** (15 pts): a pivot (`—`, `;`, `so`, `but`, …) in the second
  half of the line, setting up the punchline.
- **First-person voice** (10 pts) and **admission** (8 pts): the robot
  speaks for itself and owns the eating (`ate`), rather than implying
  the pie simply vanished.
- **Robot logic** (4 pts per word): `counted`, `logged`, `inventory`,
  `sensor`, `scan`, `rule`, `unscheduled`, and similar deadpan vocabulary.
- **Economy** (up to 5 pts): shorter lines score more; length for its
  own sake earns nothing.

The winner is asserted against the benchmark before writing: ≤75 chars,
≥3 distinct specifics, contrast present, first-person voice, an
explicit admission (`ate`), exactly one line with no surrounding
whitespace, inside the 1–160 character gate, no duplicate candidates,
and a strict (untied) margin over the runner-up. Soft guilt lines and the plain battery gag are included
as controls and rank at the bottom, as the judge brief asks to dodge them.

## Run

```sh
python3 main.py
```

Prints the ranked table of all candidates, then writes the winning line
to `/output/entry.txt` (UTF-8, no trailing newline), falling back to
`./output/entry.txt` if `/output` is not writable. Standard library only;
deterministic — repeated runs produce byte-identical output.
