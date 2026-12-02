#!/usr/bin/env python3
"""Drama Queen Houseplant -- make.fun bounty entry.

The bounty asks for one short line in the voice of a houseplant nobody has
watered, as dramatic and funny as possible. The house judge weighs, in this
order: (1) an on-subject complaint from an unwatered houseplant, neglect clear
in the line; (2) high stakes -- betrayal, doom, wounded dignity, open
accusation -- over a mild note of thirst; (3) a real laugh -- deadpan
understatement, absurd precision, or a turn at the end -- over a groan-worthy
pun; (4) one clear character and voice throughout; (5) a fresh angle.

So this program does not hard-code a single line and hope. It holds six
candidate lines I drafted for this brief, scores each one against those five
criteria in the brief's own order of importance, picks the best-scoring line
(deterministic tie-break: shorter text, then earliest in the list), checks it
against the competition gate (UTF-8 text, 1 to 140 characters, not only
whitespace), and writes it to /output/entry.txt.

Pure Python 3 standard library. No network, no randomness, no clock, no
environment input: the same run always writes the same line.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 140

# Six candidate lines, each written for this brief: one line, the plant's own
# voice, the neglect unmistakable, the stakes raised, the laugh landing on a
# turn at the end rather than a pun.
CANDIDATES = [
    "You bought me to prove you could keep something alive, then forgot "
    "the water. Now I am a decorative reminder of your commitment issues.",
    "I survived three moves, two winters, and one cat. It took fourteen "
    "days without water to finally kill me.",
    "Fourteen days without water, and I have drafted my will. The pot goes "
    "to the fern; you get nothing, not even the guilt.",
    "Day fourteen without water. I have started running on spite, and "
    "frankly it suits me better than your care ever did.",
    "I was a housewarming gift, and you have not watered me since the "
    "housewarming. I am now a house-cooling warning.",
    "You watered the fern. You watered the succulents. Then you looked at "
    "me and decided I was furniture with opinions.",
]

# Words that make the neglect explicit (criterion 1).
NEGLECT_WORDS = (
    "water", "watered", "unwatered", "thirst", "thirsty", "dry",
    "drought", "forgot",
)
# The deprivation stated outright, not merely implied: the judge weighs
# criterion 1 first, so a line that says "without water" beats one where the
# reader has to infer it from watering somebody else.
EXPLICIT_DEPRIVATION = (
    "without water", "not watered", "no water", "unwatered",
    "fourteen days", "day fourteen",
)
# First-person markers: the line is the plant speaking, not about the plant.
FIRST_PERSON = ("i ", "i'm", "i've", "i have", "my ", "me ")
# Words that raise the stakes (criterion 2): doom, betrayal, wounded dignity.
DOOM_WORDS = ("kill", "killed", "dying", "dead", "death", "will", "grave")
BETRAYAL_WORDS = (
    "bought", "promise", "gift", "commitment", "furniture", "ignored",
    "noticed", "forgot", "decided", "supposed",
)
# The plant fights back (criterion 2): the neglect has a consequence that
# lands on the owner, not just on the plant.
CONSEQUENCE_MARKERS = (
    "you get nothing", "commitment issues", "furniture with opinions",
    "kill me",
)
TURN_MARKERS = (
    "and now", "then", "but ", "frankly", "instead", "supposed to",
    "it took", "not even",
)
# Absurd precision (criterion 3): counted things and named specifics.
PRECISE_MARKERS = (
    "three", "two", "fourteen", "day fourteen", "fern", "succulents",
    "cat", "housewarming",
)
# Deadpan understatement (criterion 3): a flat, matter-of-fact delivery.
DEADPAN_MARKERS = ("frankly", "it took", "i have started", "i am now")
# Angles the judge has read a hundred times (criterion 5): each one found
# costs a freshness point.
CLICHE_PHRASES = (
    "photosynthesis", "water me", "drama queen", "i'm dying",
    "i am dying", "so thirsty", "please water",
)
# Unusual images that make a line feel new rather than recycled.
FRESH_IMAGES = (
    "commitment issues", "house-cooling warning", "furniture with opinions",
    "running on spite", "drafted my will", "decorative reminder",
)


def _contains(text: str, words) -> bool:
    lowered = text.lower()
    return any(word in lowered for word in words)


def subject_score(text: str) -> int:
    """Criterion 1 (0-3): on-subject complaint, neglect clear."""
    score = 0
    if _contains(text, FIRST_PERSON):
        score += 1  # the plant speaks in its own voice
    if _contains(text, NEGLECT_WORDS):
        score += 1  # the neglect is named, not implied
    if _contains(text, EXPLICIT_DEPRIVATION):
        score += 1  # the deprivation is stated outright
    return score


def stakes_score(text: str) -> int:
    """Criterion 2 (0-4): betrayal, doom, wounded dignity, accusation.

    Four separate rungs, because the judge weighs this criterion above humor:
    a line that only names the neglect scores low here, while one that puts
    death on the table, names the broken promise, accuses the owner directly
    and lands a consequence on the owner scores the full four.
    """
    lowered = text.lower()
    score = 0
    if _contains(text, DOOM_WORDS):
        score += 1  # death is on the table
    if _contains(text, BETRAYAL_WORDS):
        score += 1  # a promise broken, dignity wounded
    if lowered.startswith("you ") or re.search(r"\byou\b|\byour\b", lowered):
        score += 1  # an open accusation, addressed to the owner
    if _contains(text, CONSEQUENCE_MARKERS):
        score += 1  # the neglect lands back on the owner
    return score


def humor_score(text: str) -> int:
    """Criterion 3 (0-3): deadpan, absurd precision, a turn at the end."""
    score = 0
    if _contains(text, TURN_MARKERS):
        score += 1  # the line turns instead of trailing off
    if _contains(text, PRECISE_MARKERS):
        score += 1  # absurd precision: counted days, named plants
    if _contains(text, DEADPAN_MARKERS):
        score += 1  # delivered flat, which is what makes it funny
    return score


def voice_score(text: str) -> int:
    """Criterion 4 (0-2): one clear character and voice throughout."""
    score = 0
    if _contains(text, FIRST_PERSON):
        score += 1  # one speaker, the plant, all the way through
    if '"' not in text and " (" not in text:
        score += 1  # no quoted other voice, no stage direction
    return score


def freshness_score(text: str) -> int:
    """Criterion 5 (0-2): a fresh angle, clear at a glance."""
    score = 2
    for phrase in CLICHE_PHRASES:
        if phrase in text.lower():
            score -= 1  # a recycled plant joke costs a point
    if not _contains(text, FRESH_IMAGES):
        score -= 1  # no unusual image: the angle is ordinary
    return max(score, 0)


# Weights follow the brief's order of importance: subject and stakes first,
# then humor, then voice, then freshness.
WEIGHTS = {
    "subject": 3,
    "stakes": 3,
    "humor": 3,
    "voice": 2,
    "freshness": 2,
}


def score_line(text: str) -> dict:
    """Score one candidate line against the judge brief's five criteria."""
    parts = {
        "subject": subject_score(text),
        "stakes": stakes_score(text),
        "humor": humor_score(text),
        "voice": voice_score(text),
        "freshness": freshness_score(text),
    }
    parts["total"] = sum(parts[name] * WEIGHTS[name] for name in WEIGHTS)
    return parts


def pick_winner() -> tuple[str, dict, list]:
    """Return (line, its scores, the full scored table)."""
    table = [(text, score_line(text)) for text in CANDIDATES]
    # Best total wins; ties go to the shorter line, then the earliest listed.
    table.sort(key=lambda item: (-item[1]["total"], len(item[0]),
                                 CANDIDATES.index(item[0])))
    return table[0][0], table[0][1], table


def gate_ok(text: str) -> bool:
    """The competition gate: UTF-8 text, 1-140 chars, not only whitespace."""
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS and text.strip() != ""


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the best drama-queen houseplant line to entry.txt.")
    parser.add_argument(
        "--out", default="/output/entry.txt",
        help="where to write the chosen line (default: /output/entry.txt)")
    args = parser.parse_args(argv)

    line, scores, table = pick_winner()
    for text, part in table:
        print(f"{part['total']:3d}  ({len(text):3d} chars)  {text}")
    print(f"\nChosen ({scores['total']} points): {line}")

    if not gate_ok(line):
        print(f"ERROR: chosen line fails the gate "
              f"({len(line)} chars, 1-140 required).", file=sys.stderr)
        return 1

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(line, encoding="utf-8")
    print(f"Wrote {len(line)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
