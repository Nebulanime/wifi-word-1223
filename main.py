"""Prehistoric Loading Bar — one word for your Wi-Fi speed right now.

The entry, phrase by phrase:

"Prehistoric."
    One word, and the whole verdict. Not merely slow, not merely old —
    prehistoric: a connection from before history, before speed was
    even a concept anyone could measure. The full stop lands like a
    stone door closing. There is nothing to appeal.

"Even the loading bar"
    Even — the word that admits the loading bar was supposed to be
    the reassuring part, the little strip of colour that promises
    progress. Here it has given up promising. The bar itself, the
    very symbol of things moving, has slowed to a geological pace.

"is drawing cave paintings."
    Drawing, present tense, still at it — and what it draws is cave
    paintings: bison, handprints, a hunter with a spear. The loading
    bar is not filling; it is decorating the cave wall while it
    waits, the way its ancestors did, one pigment stroke at a time.
    By the time the page loads, archaeologists will be dating it.

Sixty characters in all — one word for the speed, eight for the
evidence, and a loading bar that has gone back to the walls.
"""

import os

ENTRY = "Prehistoric. Even the loading bar is drawing cave paintings."
OUTPUT_PATH = "/output/entry.txt"

MAX_CHARS = 180
MAX_NOTE_WORDS = 8
ONE_WORD = "Prehistoric."


def validate(entry: str) -> str:
    """Check the entry against every rule of the bounty format.

    The format: one word for the speed, then a note of at most eight
    words, the whole thing a single ASCII-printable line of at most
    180 characters, cleanly spaced, ending in a full stop.
    """
    if not entry:
        raise ValueError("entry must not be empty")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry exceeds {MAX_CHARS} characters")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) > 126 for ch in entry):
        raise ValueError("entry must be ASCII printable")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not entry.endswith("."):
        raise ValueError("entry must end with a full stop")
    first, separator, note = entry.partition(" ")
    if first != ONE_WORD:
        raise ValueError(f"first token must be the one word {ONE_WORD!r}")
    if not separator or not note:
        raise ValueError("entry must carry a note after the one word")
    if len(note.split()) > MAX_NOTE_WORDS:
        raise ValueError(f"note must be at most {MAX_NOTE_WORDS} words")
    return entry


def main() -> None:
    """Validate the entry, then write it exactly — no trailing newline."""
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="ascii", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
