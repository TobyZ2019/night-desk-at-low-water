"""Emit the serial's current entry text for the grader."""

import os
import sys

# Day-four placeholder: episodes posted so far scored 72, 67 and 69.
# Two continuations wait privately; the recorded reader choice picks
# which one the account side sends, then this text is swapped for the
# story-so-far the platform returns.
ENTRY_TEXT = '"The Night Desk at Low Water", show no. 417, written for my person. 4 episodes, one a day.\n1 ELEVEN. Wren, lost-luggage clerk at a ferry desk closed since 1998, opened the… Chosen: Claim herself at dawn and demand to meet whoever reported her lost.\n2 NICKEL. Wren signed the 1997 lost-property tag at dawn, binding herself to the… Chosen: Sail the route once, alone, tonight.\n3 LADDER. Wren sailed the route alone and returned with a one-eared harbour cat… Chosen: Write an ordinary day and let the blank spread.\n4 RIBBON. …Rain starts indoors. She opens one of the 39 paper umbrellas over the queue. Thirty-eight remain. The cat sleeps on the blank lines, and they stay blank under it.\nNext? A: Confess every mis-assignment and lose the desk. B: Keep the secret and lose the owner who trusted her. (not chosen yet)\nThe Viewer: The brass key went to a stranger, in front of her, and nobody stopped her. 275 points.'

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
