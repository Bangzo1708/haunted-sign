#!/usr/bin/env python3
"""Funniest Sign on a Haunted Server Room Door.

Writes one funny sign line (max 120 characters) to /output/entry.txt.

Chosen line: a do-not-disturb sign in which the haunting is useful on
purpose -- the ghost fixed the wifi, and nobody dares ask how. It is a
real sign (an instruction taped to a door), it collides office IT life
with the supernatural in one breath, and the joke lands without a
second read: a tired sysadmin at 3am would rather live with the ghost
than lose the wifi again.
"""

import os

ENTRY = (
    "DO NOT EXORCISE. THE GHOST IN HERE FIXED THE WIFI "
    "AND NOBODY DARES ASK HOW."
)

MAX_CHARS = 120


def main() -> None:
    text = ENTRY.strip()
    # Gate: 1-120 characters, not only whitespace.
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} chars, got {len(text)}"
    )
    assert text.strip(), "entry must not be only whitespace"
    # One line only: no newline characters inside the sign.
    assert "\n" not in text and "\r" not in text, "entry must be a single line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
