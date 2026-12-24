#!/usr/bin/env python3
"""One word for your Wi-Fi speed right now.

The entry is deliberately tiny, so the word has to do all the
work. "Slow" is a measurement; "Dial-up" is a memory. It dates
the connection instantly -- modem screech, one phone line, a
whole household told not to pick up the receiver -- and anyone
who lived through it feels the speed before they finish reading.

The note then spends its eight words on the consequence rather
than repeating the complaint: video calls so frozen that every
face becomes an oil painting. Nostalgia up top, evidence below.

Running the script writes ``entry.txt`` into the output
directory (``MAKEFUN_OUTPUT_DIR``, default ``/output``). The
``--selftest`` mode audits the entry against the contest limits:
180 characters overall, a single word on the first line, and a
note of at most eight words / 100 characters. Standard library
only.
"""

import os
import sys

WORD = "Dial-up"
NOTE = "my video calls are now oil paintings"
ENTRY = f"{WORD}\nNote: {NOTE}."

MAX_TOTAL_CHARS = 180
MAX_NOTE_WORDS = 8
MAX_NOTE_CHARS = 100


def audit(text):
    """Return (name, ok) pairs for every contest limit."""
    lines = text.split("\n")
    first_line = lines[0] if lines else ""
    note = ""
    if len(lines) > 1:
        note = lines[1].removeprefix("Note:").strip()
    return [
        ("total length <= 180 chars", len(text) <= MAX_TOTAL_CHARS),
        ("exactly two lines", len(lines) == 2),
        ("first line is one word", len(first_line.split()) == 1),
        ("note present", bool(note)),
        ("note <= 8 words", len(note.split()) <= MAX_NOTE_WORDS),
        ("note <= 100 chars", len(note) <= MAX_NOTE_CHARS),
    ]


def run_selftest():
    checks = audit(ENTRY)
    for name, ok in checks:
        print(f"{'ok' if ok else 'FAIL'} {name}")
    print(f"chars={len(ENTRY)} word={WORD!r} note_words={len(NOTE.split())}")
    failed = [name for name, ok in checks if not ok]
    if failed:
        print("selftest failed: " + ", ".join(failed))
        return 1
    print("selftest passed")
    return 0


def emit_entry():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    print(path)
    return 0


def main(argv):
    if "--selftest" in argv:
        return run_selftest()
    return emit_entry()


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
