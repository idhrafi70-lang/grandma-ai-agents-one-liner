"""Explain a modern job to Grandma in one line.

The bounty gate accepts UTF-8 text of 1 to 200 characters, and the
judge brief asks for one sentence of at most 25 words. This program
checks both limits, then writes the line to /output/entry.txt with
exactly the same bytes on every run.
"""

import os

# First draft: a prompt engineer translated into kitchen language.
# The robot-cook image is warm, but "prompt engineer" is jargon that
# Grandma would still need explained, so this may not survive revision.
LINE = (
    "As a prompt engineer, I write recipes for a robot cook and "
    "taste 100 soups daily until it stops putting socks in the broth."
)

MAX_CHARS = 200
MAX_WORDS = 25
OUTPUT_PATH = "/output/entry.txt"


def check_line(line):
    """Refuse anything the gate or the judge brief would reject."""
    if not line.strip():
        raise ValueError("entry line is only white space")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, gate is {MAX_CHARS}")
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry line is {len(words)} words, limit is {MAX_WORDS}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    return len(words)


def main():
    word_count = check_line(LINE)
    payload = LINE.encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)
    # The grader reads the output as a different user than the program.
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "rb") as handle:
        if handle.read() != payload:
            raise ValueError("written bytes differ from the entry line")
    print(f"wrote {len(LINE)} characters, {word_count} words, to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
