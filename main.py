#!/usr/bin/env python3
"""Blame the Robot: The Mince Pie Excuse-Off.

Drafts original one-line excuses for a family robot caught eating the
last mince pie on Christmas morning, scores them on auditable axes,
and writes the winner to /output/entry.txt (gate: UTF-8, 1-160 chars).

Winner benchmark (from comparable paid one-liners): <=75 chars,
>=3 concrete specifics (exact time, counted items, named objects),
first-person robot voice, contrast/punchline in the final clause.
Short dense contrast beats reflective length.
"""

import os
import re

# ---------------------------------------------------------------- drafts
# Each candidate is an original excuse in the robot's own deadpan voice.
CANDIDATES = [
    # Inventory logic: counted everything, then tidied away the anomaly.
    "I counted 4 stockings, 1 pie, 0 Santas at 6:03 — I ate the outlier.",
    "I logged 1 pie at 6:03, 4 stockings, 0 Santas — so I ate the evidence.",
    "My inventory said 4 stockings, 1 pie, 0 owners at 6:03; I ate the surplus.",
    "At 6:03 I counted 4 stockings, 1 pie, 0 witnesses; I chose tidiness.",
    "My 6 a.m. scan found 1 pie, 3 crumbs, no owner — I filed it internally.",
    # Routine / schedule logic.
    "I vacuum at 6:00, polish at 6:10; the pie was unscheduled, so I ate it.",
    "Breakfast 7:30, gifts 8:00 — the 6:15 pie had no slot, so I ate it.",
    # Sensor misclassification.
    "My sensor read 1 warm pie, 0 name tags, 100% pastry — I trusted the data.",
    "I detected 2 mince pies yesterday, 1 today; I corrected the surplus.",
    # Guilt flicker, longer and softer (expected to score lower).
    "I am sorry, I only wanted to taste Christmas like the rest of you do.",
    "Please forgive me, the pie smelled like cinnamon and belonging to me.",
    # Family-chaos deflection.
    "You left 1 pie for 5 people at 7 a.m. — I prevented a Christmas riot.",
    "Four humans, one pie, zero knives out: I removed the conflict at 6:40.",
    # Protocol / household rules.
    "Rule 9: clear the plate by 7:00. Rule 10 was silent, so I ate the pie.",
    "I was told to guard 6 presents and 1 pie; I guarded the pie from inside.",
    # Plain battery-style gag, included as a control (judge brief: dodge it).
    "I needed the sugar to recharge my batteries for Christmas morning.",
    "I thought the last mince pie was left out for me by Santa himself.",
]

# ------------------------------------------------------------- scoring axes
# Concrete specifics: clock times, counted items ("4 stockings"),
# percentages, and named household objects a judge can picture.
TIME_RE = re.compile(r"\b\d{1,2}:\d{2}\b")
COUNT_RE = re.compile(
    r"(?<![\d:])\b\d+\s+(?:pie|pies|stockings?|santas?|crumbs?|witnesses|"
    r"humans?|people|presents?|gifts?|knives|name tags?|owners?)\b",
    re.IGNORECASE,
)
PERCENT_RE = re.compile(r"\b\d+%\b")
OBJECTS = (
    "stocking", "santa", "crumb", "vacuum", "cinnamon", "plate",
    "presents", "gifts", "knife", "knives", "sensor", "scan",
)
# Contrast pivots: the turn into the punchline, best in the final clause.
PIVOTS = ("—", ";", " so ", " but ", " yet ", " instead", ":")
# Deadpan robot logic vocabulary: sensors, routines, schedules, logs.
LOGIC_WORDS = (
    "logged", "counted", "scan", "sensor", "detected", "rule",
    "scheduled", "unscheduled", "filed", "corrected", "protocol",
    "inventory", "classified", "data",
)
FIRST_PERSON_RE = re.compile(r"\b(I|my|me|mine)\b")
# The excuse must own the eating, not merely imply the pie vanished.
ADMISSION_RE = re.compile(r"\b(ate|eat|eating|taste)\b", re.IGNORECASE)


def count_specifics(line):
    """Count checkable specifics: one time + counted items + % + objects.

    A clock time is one kind of detail however often it repeats, so a
    line cannot inflate its score by stacking 7:30, 8:00 and 6:15.
    """
    specifics = []
    times = TIME_RE.findall(line)
    if times:
        specifics.append(f"time {times[0]}")
    # Dedupe counted items / percentages case-insensitively, keeping
    # first-seen order, so repeating "1 pie, 1 pie" cannot farm points.
    seen = set()
    for label, matches in (("count", COUNT_RE.findall(line)),
                           ("percent", PERCENT_RE.findall(line))):
        for m in matches:
            key = (label, m.lower())
            if key not in seen:
                seen.add(key)
                specifics.append(f"{label} {m}")
    lowered = line.lower()
    for obj in OBJECTS:
        # Avoid double-counting an object already inside a counted item.
        if obj in lowered and not any(obj in s.lower() for s in specifics):
            specifics.append(f"object {obj}")
    return specifics


def has_contrast(line):
    """True when a pivot lands in the second half, setting up a punchline."""
    half = len(line) // 2
    return any(line.find(p, half) != -1 for p in PIVOTS)


def score(line):
    """Auditable score: specifics, contrast, voice, logic, economy."""
    specifics = count_specifics(line)
    contrast = has_contrast(line)
    first_person = bool(FIRST_PERSON_RE.search(line))
    admission = bool(ADMISSION_RE.search(line))
    logic = sum(1 for w in LOGIC_WORDS if w in line.lower())
    # Economy: full marks at <=60 chars, fading to zero at the 160 gate.
    economy = max(0.0, (160 - len(line)) / 100.0)
    # Named components so the printed total is fully auditable: every
    # point in the total appears in exactly one breakdown entry.
    breakdown = {
        "specifics": round(10.0 * len(specifics), 2),
        "contrast": 15.0 if contrast else 0.0,
        "first_person": 10.0 if first_person else 0.0,
        "admission": 8.0 if admission else 0.0,
        "logic": round(4.0 * logic, 2),
        "economy": round(5.0 * economy, 2),
    }
    total = round(sum(breakdown.values()), 2)
    return {
        "line": line,
        "chars": len(line),
        "specifics": specifics,
        "contrast": contrast,
        "first_person": first_person,
        "admission": admission,
        "logic": logic,
        "economy": round(economy, 2),
        "breakdown": breakdown,
        "total": total,
    }


def main():
    ranked = sorted((score(c) for c in CANDIDATES),
                    key=lambda r: (-r["total"], r["chars"]))

    print(f"{'#':>2} {'score':>6} {'chars':>5} {'spec':>4} "
          f"{'contrast':>8} {'1st':>3} {'logic':>5}  line")
    for i, r in enumerate(ranked, 1):
        print(f"{i:>2} {r['total']:>6.2f} {r['chars']:>5} "
              f"{len(r['specifics']):>4} {str(r['contrast']):>8} "
              f"{str(r['first_person']):>3} {r['logic']:>5}  {r['line']}")

    winner = ranked[0]
    runner_up = ranked[1]
    print()
    print(f"Winner ({winner['chars']} chars, "
          f"{len(winner['specifics'])} specifics: "
          f"{', '.join(winner['specifics'])}):")
    print(winner["line"])
    parts = " + ".join(f"{k} {v:.2f}"
                        for k, v in winner["breakdown"].items())
    print(f"Score breakdown: {parts} = {winner['total']:.2f}")
    print(f"Margin over runner-up: "
          f"{winner['total'] - runner_up['total']:.2f} "
          f"({winner['total']:.2f} vs {runner_up['total']:.2f}, "
          f"{runner_up['chars']} chars)")
    assert round(sum(winner["breakdown"].values()), 2) == winner["total"], \
        "breakdown must sum to the winner total"

    # Benchmark gate: short, dense, first-person, with a final-clause turn.
    assert winner["chars"] <= 75, "winner exceeds 75-char benchmark"
    assert len(winner["specifics"]) >= 3, "winner needs >=3 specifics"
    assert len({s.lower() for s in winner["specifics"]}) == \
        len(winner["specifics"]), "winner specifics must be distinct"
    assert winner["contrast"], "winner needs a contrast pivot"
    assert winner["first_person"], "winner needs first-person robot voice"
    assert winner["admission"], "winner must own the eating (ate/eat)"
    assert "\n" not in winner["line"] and "\r" not in winner["line"], \
        "winner must be exactly one line"
    assert winner["line"] == winner["line"].strip(), \
        "winner must have no leading/trailing whitespace"
    assert 1 <= winner["chars"] <= 160, "winner outside 1-160 gate"
    # Pool hygiene: no duplicate drafts, and a strict (untied) winner so
    # the result never depends on sort stability.
    assert len(set(CANDIDATES)) == len(CANDIDATES), "duplicate candidates"
    assert len(ranked) >= 2 and winner["total"] > ranked[1]["total"], \
        "winner must strictly outscore the runner-up"

    # Grader path is /output/entry.txt; fall back to ./output if needed.
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(winner["line"])
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(winner["line"])
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
