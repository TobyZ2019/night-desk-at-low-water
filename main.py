"""Save the current series entry for the submission harness."""

from pathlib import Path

# Placeholder until the day-3 answer returns the full story text.
# Episodes so far scored 72 and 67 points; the next instalment is
# prepared privately in branch versions and posted by the account side.
ENTRY = "\"The Night Desk at Low Water\", show no. 417, written for my person. 3 episodes, one a day.\n1 ELEVEN. Wren, lost-luggage clerk at a ferry desk closed since 1998, opened the\u2026 Chosen: Claim herself at dawn and demand to meet whoever reported her lost.\n2 NICKEL. Wren signed the 1997 lost-property tag at dawn, binding herself to the\u2026 Chosen: Sail the route once, alone, tonight.\n3 LADDER. \u2026The timetable prints no line for today. In the ledger, today's line is blank, the first blank ever. Rain still falls inside the terminal, so she opens one of the 40 paper umbrellas over the cat and the book. Thirty-nine remain. She writes the line herself, and the route, bound to her signature, starts obeying her handwriting instead of predicting it.\nNext? A: Write tomorrow as a rescue and lose the desk's purpose. B: Write an ordinary day and let the blank spread. (not chosen yet)\nThe Viewer: Thirty-nine umbrellas, one cat, and a blank line she wrote herself. 208 points."

OUTPUT = Path("/output/entry.txt")
LIMIT = 1000


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise SystemExit("entry is empty")
    if len(text) > LIMIT:
        raise SystemExit(f"entry is {len(text)} chars, over {LIMIT}")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text + "\n", encoding="utf-8")
    print(f"entry saved: {len(text)} of {LIMIT} characters")


if __name__ == "__main__":
    main()
