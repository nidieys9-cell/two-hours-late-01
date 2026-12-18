#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse — fixed one-line entry.

Writes the chosen excuse text to $ENTRY_OUTPUT (default /output/entry.txt)
as UTF-8 with no trailing newline, validating the competition gates
(single line, 1-180 characters, at most 25 words, no leading/trailing
whitespace, no tabs) before writing and reading the file back to verify.
Standard library only; no network, no randomness — every run is identical.

Why this line (picked from a 36-candidate pool in two elimination rounds):
the opening clause does four jobs at once — address, apology, already
leaving, and a make-up-time promise — which is exactly the panic shape of
a real overslept text to a boss. The excuse itself is absurd but concrete:
sleeping through a neighbor's 7 a.m. drum practice proves how deep the
sleep was better than any claim about alarms, and the closing three words
save the punch for last, with the drum/drums echo landing the joke. The
fragment sentences keep it credible as something typed while running out
the door, and it avoids the saturated frames (alarm failure, traffic, the
dog, dead phone, snooze button, time zones, dreaming of already working).
"""

import os
import sys

ENTRY = (
    "Boss, sorry, leaving now, I'll stay late — woke up two hours late. "
    "Slept through my neighbor's 7 a.m. drum practice. I hate drums."
)

MAX_CHARS = 180
MAX_WORDS = 25


def validate(text):
    """Raise ValueError unless text satisfies every entry gate."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "\t" in text:
        raise ValueError("entry must not contain tabs")
    if any(ord(char) < 0x20 or ord(char) == 0x7F for char in text):
        raise ValueError("entry must not contain control characters")
    text.encode("utf-8")  # raises UnicodeEncodeError on lone surrogates
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    words = text.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"entry must be 1-{MAX_WORDS} words, got {len(words)}")


def main():
    validate(ENTRY)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    with open(output_path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != ENTRY:
        raise ValueError("read-back does not match the entry text")
    validate(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
