"""One-line note from a neglected houseplant.

Writes the plant's note to /output/entry.txt, where the gate reads it.
"""

import os

LINE = "I do hope your memory is holding up better than my soil \u2014 it hasn't had a drink in three weeks."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Self-check against the gate: 1-200 chars, exactly one line.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the note"
    assert 1 <= len(written) <= 200, "entry.txt outside the 1-200 char gate"
    assert "\n" not in written, "entry.txt must be a single line"


if __name__ == "__main__":
    main()
