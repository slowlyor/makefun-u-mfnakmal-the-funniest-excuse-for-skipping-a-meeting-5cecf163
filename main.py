"""The Funniest Excuse for Skipping a Meeting.

Writes one razor-sharp, single-line excuse to /output/entry.txt.
Deterministic, stdlib only, no network use.
"""

import os

ENTRY = (
    "Sorry, I have to skip \u2014 my calendar double-booked me "
    "into a meeting about this meeting, and that one has an agenda."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write exactly the line, no trailing newline: the gate counts
    # every character in the file, so nothing extra goes in.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
