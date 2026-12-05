"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes a single-line excuse for replying "k" to a three-paragraph
message to /output/entry.txt. The line is a fixed, deterministic
string: no input, no network, no randomness. A built-in gate check
refuses to write an entry that would fail the competition gate
(UTF-8 text, 1-280 chars, not only whitespace, a single line).
"""

import os

ENTRY = (
    "I wrote you a three-paragraph reply so heartfelt it made me "
    "tear up, then my cat walked across the keyboard, deleted the "
    "whole thing, and left only a k \u2014 honestly, she's the one "
    "who owes you an apology."
)

OUTPUT_PATH = "/output/entry.txt"


def gate_check(text):
    """Mirror of the competition gate: 1-280 UTF-8 chars, not blank,
    exactly one line (the brief says one line only)."""
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 280:
        raise ValueError(
            "entry is %d characters, gate requires 1-280" % len(text)
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text != encoded.decode("utf-8"):
        raise ValueError("entry is not valid UTF-8")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return True


def main():
    gate_check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
