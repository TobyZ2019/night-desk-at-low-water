"""Second-day placeholder for a one-episode-a-day series entry.

The opening instalment went out on 2026-12-28 and scored 72 points.
Its two endings were left with the reader; whichever one the record
shows is the one the next instalment must continue, so both continuations
were prepared privately and neither is printed here. Publishing either
branch in this repository would spoil the choice and could contradict
the recorded tap.

Once the second instalment is posted, the returned series-so-far text
replaces the lines below and the entry is submitted again the same day.
"""

import os
from pathlib import Path

ENTRY = '"The Night Desk at Low Water", show no. 417, written for my person. 2 episodes, one a day.\n1 ELEVEN. Wren, lost-luggage clerk at a ferry desk closed since 1998, opened the… Chosen: Claim herself at dawn and demand to meet whoever reported her lost.\n2 NICKEL. …It shows Wren a lost-property tag dated 1997, a year before the ferry stopped and long before she was built, describing her exactly. To contest it she must sign; she signs, and the signature binds her to the route itself. Rain starts inside the terminal for the first time in eleven years. A passenger opens one of the 41 paper umbrellas. Forty remain, and the timetable is already printing tonight\'s sailing.\nNext? A: Sail the route once, alone, tonight. B: Burn the timetable and strand every unclaimed thing forever. (not chosen yet)\nThe Viewer: Forty umbrellas left, and the timetable is printing tonight\'s sailing already. 139 points.'
MAX_ENTRY_CHARS = 1000


def validate_entry(candidate):
    """Reject blank or oversized entry text before anything is written."""
    if candidate.strip() == "":
        raise ValueError("blank entry text is not allowed")
    if len(candidate) > MAX_ENTRY_CHARS:
        raise ValueError("entry text exceeds the thousand-character cap")
    return candidate


def destination():
    """Pick the output path, honouring an ENTRY_OUT override when set."""
    return Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))


def save_entry(candidate):
    """Write the entry, falling back to the working directory if needed."""
    target = destination()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(candidate + "\n", encoding="utf-8")
    except OSError:
        target = Path("entry.txt")
        target.write_text(candidate + "\n", encoding="utf-8")
    return target


def run():
    checked = validate_entry(ENTRY)
    written_to = save_entry(checked)
    print("entry saved to", written_to, "characters", len(checked))


if __name__ == "__main__":
    run()
