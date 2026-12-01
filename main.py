"""The Dinner Table Argument Line — make.fun entry.

Writes one single-sentence unpopular food opinion to entry.txt.

Decision record — candidates weighed against the judge's criteria
(real unpopular opinion first, then wit, originality, relatability,
brevity; shock value for its own sake does not count):

A. "Pineapple belongs on pizza, and anyone who says otherwise has never
   actually tasted it with jalapeños."
   REJECTED: the pineapple-on-pizza take is the most reheated trope in
   food arguments. Fails originality outright; the judge has seen it a
   thousand times and it would lose to any fresher line.

B. "Salt belongs on watermelon, and a fruit salad without it is just wet
   confetti."
   REJECTED (close second): the "wet confetti" turn is genuinely witty
   and the opinion is real, but too few people at an average table have
   a stake in salted watermelon — it is a niche regional habit, so it
   scores weakly on relatability, the fourth criterion.

C. "Cereal is better dry, straight from the box, and milk is just the
   thing that ruins it."
   REJECTED: a strong unpopular opinion and very relatable, but cereal
   takes ("cereal is soup", "milk first vs cereal first") are a crowded
   lane in one-liner contests, and the punch lands flatter than D's —
   it reads as a complaint rather than a line someone blurts out
   mid-meal.

D. CHOSEN: "Butter belongs on the table, not in the fridge, and cold
   butter on warm toast is a crime the whole family enables."
   - Real unpopular opinion: fridge vs. counter butter is a genuine,
     recurring household argument.
   - Wit: "a crime the whole family enables" turns a mundane habit
     into an accusation with a punchline.
   - Originality: butter storage is not a tired contest trope.
   - Relatability: everyone at the table has torn toast with cold
     butter; the whole table has a stake.
   - Brevity: 22 words, 114 characters, one sentence, well under the
     180-character gate and the ~25-word ask.
"""

import os

LINE = (
    "Butter belongs on the table, not in the fridge, and cold butter "
    "on warm toast is a crime the whole family enables."
)


def main() -> None:
    # Self-check against the sealed gate before writing: one sentence,
    # 1-180 characters, about 25 words at most. Fail loudly rather
    # than submit an invalid entry.
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars"
    assert LINE.count(".") == 1 and LINE.endswith("."), "must be one sentence"
    assert len(LINE.split()) <= 25, f"line is {len(LINE.split())} words"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts every character (1-180).
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} chars, {len(LINE.split())} words: {LINE}")


if __name__ == "__main__":
    main()
