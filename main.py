#!/usr/bin/env python3
"""The 3 A.M. Outage Status Page: one calm line to /output/entry.txt.

A good 3 A.M. status line answers four questions in one breath: what
happened, who owns it, what the reader should not do, and when the
next word comes. The line is assembled from those four beats so each
one stays short. Standard library only, no network. An optional
argument overrides the output path for local testing.
"""

import sys
from pathlib import Path

MAX_CHARACTERS = 140  # the gate: 1..140 characters of UTF-8 text
DEFAULT_OUTPUT = Path("/output/entry.txt")

BEATS = (
    "We're down,",                 # what happened, plainly
    "we're on it,",                # who owns it
    "and nobody needs to refresh:",  # what not to do
    "the next update lands in 15 minutes, coffee first.",  # when, kindly
)


def compose_line(beats=BEATS):
    line = " ".join(beats)
    if not 1 <= len(line) <= MAX_CHARACTERS:
        raise ValueError(f"line is {len(line)} characters, gate is {MAX_CHARACTERS}")
    return line


def emit(line, destination):
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8", newline="\n")
    destination.chmod(0o644)


def main(argv):
    destination = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUTPUT
    emit(compose_line(), destination)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
