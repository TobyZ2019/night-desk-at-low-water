"""Day-six printer for the ferry-desk serial.

Scores so far: 72, 67, 69, 67, 63. Cumulative 338, rank 128/920.
Episode five kept the secret; thirty-six umbrellas remain after six.
The live series text arrives in entry.txt, replaced by the
submitting side. This file must not be edited after authoring.
"""

import os

MAX_CHARS = 1000
BASE = os.path.dirname(os.path.abspath(__file__))


def read_entry():
    """Load the entry text stored beside this script."""
    entry_path = os.path.join(BASE, "entry.txt")
    with open(entry_path, encoding="utf-8") as handle:
        return handle.read()


def clean(text):
    flat = " ".join(text.split())
    if not flat:
        raise ValueError("entry text is empty")
    if len(flat) > MAX_CHARS:
        raise ValueError(f"entry has {len(flat)} chars, max {MAX_CHARS}")
    return flat


def main():
    rendered = clean(read_entry())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(rendered + "\n")


if __name__ == "__main__":
    main()
