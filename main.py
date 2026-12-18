"""Past Me Quit Without Notice.

Entry for "The Funniest Excuse for Missing a Meeting":
writes one excuse line to /output/entry.txt.
"""

import os

LINE = "Sorry, I outsourced remembering to Past Me, who quit without notice."
OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Check the gate: one English sentence, 1-150 chars, at most 20 words.

    Also rejects empty input, surrounding padding, and embedded newlines,
    so the file written to /output/entry.txt is exactly the one line.
    """
    if not line:
        raise ValueError("line must not be empty")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing padding")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= 150:
        raise ValueError("line must be 1-150 characters")
    if len(line.split()) > 20:
        raise ValueError("line must be at most 20 words")
    return line


def main():
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
