"""Friday 5 PM Hotfix: the sharpest one-line commit message (round 2).

Round 1 line ranked 62 of 2325 (68.7% judge win rate). For round 2 the
line is sharpened: same concrete breakage (5pm deploy 500s on a null
timezone) and same minimal fix (one-line guard, no tests), but the
punchline is fresher -- the twist is that production itself was the
test, which is both the honest Friday-5pm confession and the joke.

Variants drafted for round 2 (strongest chosen):
  A (submitted): "... one-line guard, no tests, prod was the test"
  B (rejected):  "... one-line guard, zero tests, Monday owns it now"
  C (rejected):  "... one-line guard, no tests, shipped it from the bar"
A wins: freshest twist (production itself was the test), tightest
wording, and it stands apart from the neighbouring "revert" lines on
the round 1 board.

Assembles the entry line from its parts, verifies the finished line
against the properties a real commit subject needs, prints it, and
writes it to $MAKEFUN_OUTPUT_DIR/entry.txt (or ./entry.txt locally).

Stdlib only. No clock, no network, no randomness: two runs produce
byte-identical output.
"""

import os
import sys


def build_line():
    """Assemble the commit message from its parts."""
    scope = "hotfix"
    trigger = "5pm deploy 500s on null timezone"
    fix = "one-line guard"
    honesty = "no tests"
    punchline = "prod was the test"
    return f"{scope}: {trigger} \u2014 {fix}, {honesty}, {punchline}"


def verify(line):
    """Check the finished line; raise if any property fails."""
    words = line.split()
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not start or end with whitespace")
    if not line.startswith("hotfix:"):
        raise ValueError("line must start with the hotfix scope")
    if "500" not in line or "null timezone" not in line:
        raise ValueError("line must name the concrete breakage")
    if "one-line guard" not in line:
        raise ValueError("line must name the minimal fix")
    if "prod was the test" not in line:
        raise ValueError("line must carry the twist punchline")
    if not 8 <= len(words) <= 20:
        raise ValueError(f"word count {len(words)} outside 8..20")
    if len(line) > 140:
        raise ValueError(f"line is {len(line)} chars, over 140")
    if line.count("\u2014") != 1:
        raise ValueError("line must carry exactly one em dash")
    return len(words)


def verify_written(path, line):
    """Read entry.txt back and prove it holds exactly the line."""
    with open(path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")  # raises on non-UTF-8 bytes
    if text != line + "\n":
        raise ValueError("entry.txt does not match the verified line")
    if not text.endswith("\n") or text.endswith("\n\n"):
        raise ValueError("entry.txt must end with exactly one newline")


def main():
    line = build_line()
    word_count = verify(line)
    print(line)
    print(f"chars={len(line)} words={word_count}", file=sys.stderr)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    verify_written(path, line)
    print(f"verified entry.txt ({len(line)} chars, {word_count} words)",
          file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
