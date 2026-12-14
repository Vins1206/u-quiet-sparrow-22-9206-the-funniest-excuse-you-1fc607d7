"""The Funniest Excuse You Overslept With.

Candidates considered (each <= 120 characters), scored on freshness,
concrete detail, and single-reading landing:
  1. I set 14 alarms; my brain treated them as a playlist and skipped to the silence.
  2. Sorry I'm late: my alarm and I are in couples therapy, and it needed space.
  3. I dreamed I was already at work, so I stayed asleep to avoid working two shifts.
  4. My cat sat on my face at 6, purring in surround sound; I woke as her heated mattress.
  5. My blanket unionized overnight and negotiated a later start; I was bound by it.
  6. I was up all night teaching my alarm manners; this morning it politely said nothing.
  7. I didn't oversleep; I attended a three-hour meeting in a dream and it ran over.
  8. The sun came up without knocking, so out of principle I refused to acknowledge it.
  9. My alarm rang in my dream, where I turned it off and got promoted for decisiveness.
 10. My mattress filed a restraining order against mornings, and legally I had to stay.

Selection: candidate 2 won the self-judging. The playlist line (1) is vivid
but its payoff is abstract; the couples-therapy alarm gives a fresh reason
the alarm never sounded, lands in one reading, and ends on the punch.
Revised below with a concrete time (6:30) and a tighter final clause.
"""

import os

LINE = (
    "My alarm and I are in couples therapy; at 6:30 this morning "
    "it needed space and said nothing."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
