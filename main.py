"""One-Line Office Joke Laugh-Off — make.fun entry.

Competition: u-pucuys-one-line-office-joke-laugh-off-6a6d93c1
("One-Line Office Joke Laugh-Off", $2, 1 paid place, closes 2026-12-04 09:40 WIB)

The program writes exactly ONE single-line office joke (1-200 characters)
to $OUTPUT_PATH (default /output/entry.txt).

Candidate jokes, scored 0-5 against the kit's judge criteria
(most important first):
  1. Office life at its centre (meeting / manager / deadline / cubicle / commute)
  2. Earns a real laugh on first read — repeatable by the coffee machine
  3. Fresh twist a practised reader of office jokes has NOT met before
     (no recycled printer / meeting / Monday punchlines)
  4. One tight line, every word works, no throat-clearing, no explained punchline
  5. Speaks to anyone who has sat in an open-plan office this year

Candidates (score = [c1, c2, c3, c4, c5], total /25):

  A. "My calendar finally has a free hour, so I've scheduled a meeting
      to celebrate it."
     [5, 4, 4, 4, 5] = 22 — strong, but "meeting about meetings" is well worn.
  B. "Our manager said the deadline was flexible, then scheduled the launch
      party for the day before it."
     [5, 3, 3, 4, 4] = 19 — reads more like a complaint than a joke.
  C. "I hot-desked next to the office fridge and now I know everyone's
      lunch better than their names."
     [5, 4, 5, 4, 4] = 22 — vivid and fresh, but the laugh lands softly.
  D. "The standup lasted 45 minutes because everyone stood up for the part
      where they said they were blocked."
     [5, 4, 4, 3, 4] = 20 — funny image, but the wording is loose.
  E. "My out-of-office reply says I'm away, but my manager still got a
      read receipt from my soul."
     [5, 3, 4, 3, 4] = 19 — the "soul" twist is doing all the work.
  F. "I replied-all to decline the reply-all thread about replying-all."
     [5, 4, 4, 5, 5] = 23 — WINNER. The joke eats itself: the only way to
     escape the reply-all thread is to reply-all. Tight (65 chars), zero
     setup, instantly repeatable, and the self-referential loop is a twist
     the standard reply-all gag does not have.
  G. "Our performance review form asks for my biggest achievement, and
      honestly, it is surviving the performance review form."
     [5, 4, 4, 4, 4] = 21 — good, but the form-eats-itself gag is familiar.
  H. "The commute is the only meeting where everyone shows up on time and
      nobody says a word."
     [5, 4, 4, 5, 4] = 22 — clean and true, but closer to an observation
     than a punchline.

Winner: F — the reply-all recursion. It is the tightest line of the set,
every word earns its place, and the punchline is the sentence itself:
declining the thread is the very act the thread is about.
"""

import os
import sys

JOKE = "I replied-all to decline the reply-all thread about replying-all."

MIN_CHARS = 1
MAX_CHARS = 200


def validate(joke: str) -> None:
    """Self-check the joke against the competition's hard rules."""
    if not joke:
        raise ValueError("joke must not be empty")
    if "\n" in joke or "\r" in joke:
        raise ValueError("joke must be a single line")
    if not MIN_CHARS <= len(joke) <= MAX_CHARS:
        raise ValueError(
            f"joke must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(joke)}"
        )
    if not joke.endswith("."):
        raise ValueError("joke must end with a full stop")


def main() -> int:
    validate(JOKE)

    output_path = os.environ.get("OUTPUT_PATH") or "/output/entry.txt"
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")

    # Verify the round-trip: read it back and confirm it is exactly the joke.
    with open(output_path, "r", encoding="utf-8") as f:
        written = f.read()

    if written != JOKE + "\n":
        raise ValueError("round-trip check failed: file content differs from joke")

    print(f"Wrote {len(JOKE)}-character joke to {output_path}")
    print(JOKE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
