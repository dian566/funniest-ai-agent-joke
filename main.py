#!/usr/bin/env python3
"""The Funniest AI Agent Joke — writes one joke about AI agents to /output/entry.txt.

One line, 280 characters or fewer: a joke about how AI agents talk, reason,
apologize, and confidently get things wrong.
"""

import os

ENTRY = "The agent apologized for the error, then apologized for apologizing, then confidently explained that the apology was the correct output all along."
MAX_LEN = 280

def validate(entry):
    """The gate requires UTF-8 text of 1 to 280 characters, not only whitespace.

    The bounty asks for a single line, so a line break anywhere in the entry
    is rejected too: the joke must land in one line, not smuggle in a second.
    """
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    entry.encode("utf-8")  # raises UnicodeEncodeError on non-UTF-8 content
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line, no line breaks allowed")
    if entry != entry.strip():
        raise ValueError("entry must not start or end with whitespace")
    if not 1 <= len(entry) <= MAX_LEN:
        raise ValueError(f"entry must be 1-{MAX_LEN} characters, got {len(entry)}")
    return entry

def main():
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)

if __name__ == "__main__":
    main()
