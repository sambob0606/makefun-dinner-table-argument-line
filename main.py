"""The Dinner Table Argument Line.

Writes one plain-text sentence to /output/entry.txt: an unpopular food
opinion short enough to land before anyone reaches for the salt.
"""

import os
import sys

# The entry: one sentence, one line. The first draft ran 99 characters and
# buried the punch under padding, so it was cut to the bone: nine words,
# one metaphor, nowhere for a mayonnaise defender to hide.
LINE = "Mayonnaise is just lotion that got a food license."

MAX_CHARS = 180
DEFAULT_OUT = "/output/entry.txt"


def entry_text() -> str:
    """Return the entry line, refusing anything the gate would reject."""
    text = LINE.strip()
    if not text:
        raise ValueError("entry line is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry line must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry line is {len(text)} chars, cap is {MAX_CHARS}")
    return text


def main() -> int:
    out_path = os.environ.get("ENTRY_OUT", DEFAULT_OUT)
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(entry_text())
    return 0


if __name__ == "__main__":
    sys.exit(main())
