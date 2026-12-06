"""Hot Take — make.fun entry program.

Reads the single-line hot take from entry.txt, validates it against the
competition gate (UTF-8 text, 1 to 199 characters, not only whitespace),
and writes it to /output/entry.txt for the judge.

Standard library only. No network access.
"""

import os
import sys

MAX_CHARS = 199
MIN_CHARS = 1

# Words the take must contain: it is a claim about AI coding agents and
# about code review, the two named practices the line is built on.
REQUIRED_WORDS = ("coding agents", "code reviews")


def load_take(path):
    with open(path, "r", encoding="utf-8") as handle:
        return handle.read()


def validate(take):
    text = take.strip()
    if not text:
        raise ValueError("entry is empty or only whitespace")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, outside the %d-%d range"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("entry contains control characters")
    if not text.endswith("."):
        raise ValueError("entry must be one sentence ending in a full stop")
    if text.count(".") != 1:
        raise ValueError("entry must be a single sentence, not several")
    lowered = text.lower()
    for word in REQUIRED_WORDS:
        if word not in lowered:
            raise ValueError("entry is missing required phrase: %r" % word)
    return text


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    take = load_take(os.path.join(here, "entry.txt"))
    text = validate(take)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)
    print("wrote %s (%d characters)" % (output_path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
