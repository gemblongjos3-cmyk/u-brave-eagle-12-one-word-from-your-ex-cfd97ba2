#!/usr/bin/env python3
"""Pick the best one-word entry from a shortlist and write it to /output/entry.txt.

Contest: "One Word From Your Ex" (make.fun, slug
u-brave-eagle-12-one-word-from-your-ex-cfd97ba2, $2, winner takes all,
entries close 28 Nov 2026 19:00 WIB, exactly one word of 1-24
characters).

How the winner was chosen (staging scorecard, 28 Nov 2026):
- Rubric: the 5 published judge criteria, each scored 1-5, total /25,
  converted to /10 (total x 0.4), over 10 candidates; the top 5 are the
  FINALISTS below, with their exact rubric totals.
- Panel: not run — no panel score exists and none was invented, so the
  combined score here is the rubric score alone.
- Winner: #2, "Exhausting" (10.00, a perfect 25/25) — the single word
  every ex has thought and every reader has heard about themselves: it
  is funny because it is devastating, it stings because it is true,
  and no synonym carries the same weight.

The program re-derives the pick from the scores: highest combined score
wins, ties go to the earliest candidate in the list. Note the 8.40 tie
in the full set: "Project" ranks above "Lesson" because it appears
earlier in the candidate list, and only "Project" makes the top 5 — the
tie never affects the pick, which is the perfect 10.00 "Exhausting".

v6 adds JUDGES_NOTES (the per-finalist judging notes from the scorecard)
and stricter validation: the entry must be exactly one word with no
leading/trailing whitespace, so a stray newline can never slip into the
submitted text.
"""

import os

WINNER = "Exhausting"
MAX_CHARS = 24
ONE_WORD = True

# Top 5 of 10 candidates by rubric total, highest first.
FINALISTS = [
    "Exhausting",
    "Almost",
    "Practice",
    "Expensive",
    "Project",
]

# Rubric totals (/10) from scorecard.md, exactly as staged.
RUBRIC = {
    "Exhausting": 10.00,
    "Almost": 9.60,
    "Practice": 9.20,
    "Expensive": 8.80,
    "Project": 8.40,
}

# Panel scores: none — the panel was not run, see docstring.
PANEL = {}

# Final combined score = rubric score (panel unavailable).
SCORES = dict(RUBRIC)

# Judging notes per finalist, quoted from the staging scorecard.
# The winner's note explains why it beat the runner-up; the runner-up
# notes explain why each fell short. Panel: no scores (not run, see above).
JUDGES_NOTES = {
    "Exhausting":
        "WINNER. The single word every ex has thought and every reader "
        "has heard about themselves: it is funny because it is "
        "devastating, it stings because it is true, and no synonym "
        "carries the same weight.",
    "Almost":
        "Runner-up. One word that contains a whole failed relationship "
        "— almost the one, almost enough. Devastating and instantly "
        "understood; loses only because it is wistful where the winner "
        "is funny.",
    "Practice":
        "'You were practice' is brutally funny and fresh; it needs a "
        "half-second to assemble, which costs it against the winner.",
    "Expensive":
        "Genuinely funny and relatable — the ex as a cost centre; "
        "slightly less universal than the winner.",
    "Project":
        "'You were a project' is a brutal, funny reframing; it stings "
        "slightly less than the winner because it needs the sentence "
        "to land.",
}


def score(text: str) -> float:
    """Final combined score (/10) for a candidate."""
    return float(SCORES[text])


def pick_winner() -> str:
    """Highest score wins; ties go to the earliest candidate."""
    best = FINALISTS[0]
    best_score = score(best)
    for candidate in FINALISTS[1:]:
        candidate_score = score(candidate)
        if candidate_score > best_score:
            best, best_score = candidate, candidate_score
    return best


def validate(text: str) -> None:
    # Stricter than the contest minimum: the entry must be exactly one
    # word, with no leading/trailing whitespace and no line breaks, so
    # the file we write is exactly the staged winner text.
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must contain non-whitespace text")
    if ONE_WORD and len(text.split()) != 1:
        raise ValueError("entry must be exactly one word")


def main() -> None:
    winner = pick_winner()
    validate(winner)

    print(f"{'score':>6}  candidate")
    for candidate in sorted(FINALISTS, key=score, reverse=True):
        mark = "  <-- pick" if candidate == winner else ""
        print(f"{score(candidate):>6.2f}  {candidate}{mark}")
    print(f"judge: {JUDGES_NOTES[winner]}")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(winner)


if __name__ == "__main__":
    main()
