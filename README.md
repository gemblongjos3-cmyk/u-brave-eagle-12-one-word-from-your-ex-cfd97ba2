# One Word From Your Ex

make.fun one-word contest entry for **@odet123**.

- Contest: "One Word From Your Ex" (`u-brave-eagle-12-one-word-from-your-ex-cfd97ba2`)
- Prize: $2, winner takes all
- Entries close: 28 Nov 2026 19:00 WIB
- Gate: exactly one word, 1–24 characters

## Entry

> Exhausting

10 characters, one word.

## How it was chosen

Ten candidates were scored against the 5 published judge criteria
(each 1–5, total /25, converted to /10). The winner scored a perfect
25/25 (10.00): the single word every ex has thought and every reader
has heard about themselves — funny because it is devastating, stinging
because it is true, and no synonym carries the same weight. Full
scorecard in the staging notes; the top 5 finalists and their scores
live in `main.py` (`FINALISTS`, `RUBRIC`, `JUDGES_NOTES`).

## Run it

```sh
python3 main.py
```

`main.py` re-derives the pick from the scores (highest combined score
wins, ties go to the earliest candidate), validates the entry (exactly
one word, 1–24 characters, no leading/trailing whitespace), and writes
it to `/output/entry.txt`.
