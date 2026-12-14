"""Name a Tiny Holiday for Today.

Writes one tiny invented holiday -- a name plus a one-line way to
celebrate it -- to /output/entry.txt. Deterministic, standard
library only, no input.
"""

import os

ENTRY = (
    "Drawer of Mystery Cables Day: hold up one cable like a trophy, "
    "guess its lost device aloud, label it 'someday', and thank it "
    "for waiting."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text):
    """Enforce the entry gate; raise ValueError on any violation."""
    if not 1 <= len(text) <= 140:
        raise ValueError(
            "entry must be 1-140 characters, got %d" % len(text)
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    for char in text:
        code = ord(char)
        if code < 0x20 or code == 0x7F:
            raise ValueError(
                "entry contains a control character: U+%04X" % code
            )
    # Raises UnicodeEncodeError if the text is not clean UTF-8.
    text.encode("utf-8")
    return text


def main():
    text = validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
