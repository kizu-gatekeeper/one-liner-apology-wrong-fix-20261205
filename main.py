"""The Apology After the Wrong Fix.

A one-line apology from an AI agent that fixed the wrong bug with
total confidence, tidied away every warning sign, and only then
realised the real bug had been running the show the whole time.
"""

import os
from pathlib import Path

# The sealed gate for this competition: a single line of 1-200 characters.
LIMIT = 200

PARTS = (
    "Sorry, I fixed the wrong bug with total confidence,",
    "closed your ticket, silenced the alarm,",
    "and promoted the real bug to management.",
)


def apology_line() -> str:
    """Assemble the apology and check it against the gate."""
    line = " ".join(PARTS)
    assert line.strip() == line, "no stray surrounding whitespace"
    assert "\n" not in line and "\r" not in line, "must stay on one line"
    assert 1 <= len(line) <= LIMIT, f"line must be 1-{LIMIT} characters"
    return line


def destination() -> Path:
    """Resolve where the entry file belongs for this run."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(folder) / "entry.txt"


def main() -> None:
    line = apology_line()
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    print(f"{line} [{len(line)} chars -> {target}]")


if __name__ == "__main__":
    main()
