#!/usr/bin/env python3
"""Round 2 polish: the sharpest one-line commit message for a Friday 5 PM hotfix.

Round 1 ranked 62 of 2,325 (68.7% judge win rate) with a line ending
"blame Monday". For round 2 the breakage and the fix stay the same --
the 5pm deploy 500s on a null timezone, fixed by a one-line guard with
no tests -- but the punchline is sharper: production itself was the
test. That twist is the whole joke: the confession and the fix in one
breath, and it stands apart from the "revert" lines around it.

The line is built from a word list, not pasted as a literal, and every
property a real commit subject needs is checked from the finished line
against a small table of rules before anything is written out.

Usage: python3 main.py
Output: prints the line and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt
(or ./entry.txt when that variable is unset).

Stdlib only. No clock, no network, no randomness, no environment
reads besides the output directory: two runs are byte-identical.
"""

import os
import sys

# The commit message, word by word. Joining with single spaces is what
# makes it one line; the em dash is its own word, as in the round 1 line.
WORDS = [
    "hotfix:", "5pm", "deploy", "500s", "on", "null", "timezone",
    "—", "one-line", "guard,", "no", "tests,",
    "prod", "was", "the", "test",
]

# (rule name, what the finished line must satisfy)
RULES = [
    ("single-line", lambda line: "\n" not in line and "\r" not in line),
    ("no-padding", lambda line: line == line.strip()),
    ("hotfix-scope", lambda line: line.startswith("hotfix:")),
    ("names-the-breakage", lambda line: "500s" in line and "null timezone" in line),
    ("names-the-fix", lambda line: "one-line guard" in line),
    ("carries-the-twist", lambda line: line.endswith("prod was the test")),
    ("one-em-dash", lambda line: line.count("—") == 1),
    ("no-double-space", lambda line: "  " not in line),
    ("no-trailing-period", lambda line: not line.endswith(".")),
    ("word-count", lambda line: 8 <= len(line.split()) <= 20),
    ("char-count", lambda line: len(line) <= 140),
]


def compose():
    """Join the word list into the commit message."""
    if not WORDS or any(not word or word.isspace() for word in WORDS):
        raise ValueError("word list must hold only non-empty words")
    return " ".join(WORDS)


def check(line):
    """Run every rule over the finished line; raise naming the first miss."""
    failures = [name for name, rule in RULES if not rule(line)]
    if failures:
        raise ValueError("rule failed: " + ", ".join(failures))
    return len(line.split())


def write_and_prove(path, line):
    """Write entry.txt, then read it back and prove it holds exactly the line."""
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    with open(path, "rb") as handle:
        raw = handle.read()
    text = raw.decode("utf-8")  # raises on non-UTF-8 bytes
    if text != line + "\n":
        raise ValueError("entry.txt does not match the verified line")
    if not text.endswith("\n") or text.endswith("\n\n"):
        raise ValueError("entry.txt must end with exactly one newline")


def main(argv=None):
    """Compose the line, check it, print it, write entry.txt."""
    del argv  # no command-line arguments are read
    line = compose()
    if compose() != line:
        raise ValueError("compose is not deterministic")
    words = check(line)
    print(line)
    print(f"chars={len(line)} words={words}", file=sys.stderr)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    write_and_prove(os.path.join(out_dir, "entry.txt"), line)
    print(f"verified entry.txt ({len(line)} chars, {words} words)",
          file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
