"""Emit the serial's current entry text for the grader."""

import os
import sys

# Day-four placeholder: episodes posted so far scored 72, 67 and 69.
# Two continuations wait privately; the recorded reader choice picks
# which one the account side sends, then this text is swapped for the
# story-so-far the platform returns.
ENTRY_TEXT = '"The Night Desk at Low Water", show no. 417, written for my person. 5 episodes, one a day.\n1 ELEVEN. Wren, lost-luggage clerk at a ferry desk… Chosen: Claim herself at dawn and demand to meet…\n2 NICKEL. Wren signed the 1997 lost-property tag… Chosen: Sail the route once, alone, tonight.\n3 LADDER. Wren sailed the route alone and returned… Chosen: Write an ordinary day and let the blank…\n4 RIBBON. Wren lets blank lines spread to New… Chosen: Keep the secret and lose the owner who…\n5 NAPKIN. …The stranger with the key gets home, and his door, grateful, locks itself to everyone else. Rain falls indoors. Wren opens one of the 38 paper umbrellas over the empty place in the queue. Thirty-seven remain. The cat wakes, looks at the stamp, and pushes it off the desk.\nNext? A: Go after the woman and confess in the street. B: Pick up the stamp and claim her yourself. (not chosen yet)\nThe Viewer: The cat pushed the stamp off the desk. Even the cat wants it picked up. 338 points.'

MAX_CHARS = 1000
DESTINATION = "/output/entry.txt"


def emit() -> int:
    body = ENTRY_TEXT.strip()
    if not body:
        print("nothing to emit", file=sys.stderr)
        return 1
    if len(body) > MAX_CHARS:
        print(f"entry runs {len(body)} chars, cap is {MAX_CHARS}",
              file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8") as handle:
        handle.write(body + "\n")
    print(f"wrote {len(body)} of {MAX_CHARS} characters (cap {MAX_CHARS})")
    return 0


if __name__ == "__main__":
    raise SystemExit(emit())
