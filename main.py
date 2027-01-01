"""Ferry-desk serial, day five entry printer.

Episode scores: 72, 67, 69, 67. Cumulative 275, rank 124/782.
Thirty-seven paper umbrellas remain after episode five.
The submitting side replaces entry.txt with the live series text;
this file itself stays exactly as authored here.
"""

import os

LIMIT = 1000
HERE = os.path.dirname(os.path.abspath(__file__))


def load_entry():
    """Read the live entry text sitting beside this file."""
    path = os.path.join(HERE, "entry.txt")
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def render_entry(text):
    cleaned = " ".join(text.split())
    if len(cleaned) > LIMIT:
        raise ValueError(
            f"entry is {len(cleaned)} characters; limit is {LIMIT}"
        )
    if not cleaned:
        raise ValueError("entry is empty")
    return cleaned


def main():
    """Write the cleaned entry where the grader expects it."""
    os.makedirs("/output", exist_ok=True)
    rendered = render_entry(load_entry())
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(rendered + "\n")


if __name__ == "__main__":
    main()
