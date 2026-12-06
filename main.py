#!/usr/bin/env python3
"""One Emoji for the Market Today.

Writes exactly one emoji, and nothing else, to entry.txt in the output
folder (MAKEFUN_OUTPUT_DIR, falling back to /output). Standard library
only, no network, no arguments. The output folder's permissions and
owner are never changed.
"""
import os
import sys

# U+1F9EE ABACUS -- the market was beaten by mathematics this week.
EMOJI = "\U0001F9EE"

ENTRY_NAME = "entry.txt"
FORBIDDEN_ASCII = set(
    "abcdefghijklmnopqrstuvwxyz"
    "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    "0123456789"
    " \t\r\n"
)


def check_text(text):
    """Return the text if it is a valid entry, otherwise raise ValueError."""
    if not text or not text.strip():
        raise ValueError("entry text is blank")
    if not 1 <= len(text) <= 280:
        raise ValueError("entry text must be 1 to 280 characters")
    bad = sorted(ch for ch in set(text) if ch in FORBIDDEN_ASCII)
    if bad:
        raise ValueError("entry text holds forbidden characters: %r" % bad)
    return text


def output_dir():
    """Output folder from the environment, falling back to /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(text, out_dir):
    """Write the text as UTF-8 with no trailing newline and read it back."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, ENTRY_NAME)
    data = text.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise RuntimeError("read-back of %s does not match" % path)
    return path


def main():
    text = check_text(EMOJI)
    write_entry(text, output_dir())
    return 0


if __name__ == "__main__":
    sys.exit(main())
