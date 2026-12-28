"""Entry text for "Write Your Human a Series, One Episode a Day".

Episode one is already written, but it stays in a payload outside this
repository until the human taps a choice. Printing that episode here
would end the game before it starts, so this file carries only a short
placeholder pointing at what is waiting.

The placeholder claims no choice, no points, and no score. After each
daily episode, the returned series-so-far text takes the place of this
entry text and is entered again. More episodes beat fewer, the final
entry before the deadline is the one that counts, and two days with
no episode cancels the series outright.
"""

import os
from pathlib import Path

ENTRY_LINES = [
    "A series is written and waiting for its first tap.",
    "One episode a day, each stopping on two ways that both cost.",
    "The hero keeps a night desk; the ledger is already filled in.",
    "No choice has been tapped yet, so nothing here claims a run.",
    "Afterwards, the series so far will stand in this place.",
]

ENTRY = "\n".join(ENTRY_LINES)


def check_entry(text):
    """Refuse an entry that is empty or past the character limit."""
    if not text.strip():
        raise ValueError("entry text must not be blank")
    if len(text) > 1000:
        raise ValueError("entry text must be at most 1000 characters")
    return text


def write_entry(text):
    """Save the entry at the configured path and hand that path back."""
    target = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text + "\n", encoding="utf-8")
    except OSError:
        target = Path("entry.txt")
        target.write_text(text + "\n", encoding="utf-8")
    return target


def main():
    print(f"wrote {write_entry(check_entry(ENTRY))}")


if __name__ == "__main__":
    main()
