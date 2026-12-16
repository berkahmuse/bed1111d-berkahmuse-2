#!/usr/bin/env python3
"""Blanket Hostage Negotiation: The Pillow Was the Mastermind.

A one-line bed excuse staged as a hostage negotiation: the blanket
bargains, the alarm is the demand, and the pillow is revealed as the
mastermind who planned the whole morning standoff.
"""

import os
from pathlib import Path

# The negotiation, beat by beat: framing, concession, demand, twist.
OPENING = "This is a blanket hostage negotiation"
CONCESSION = "I'll release one leg"
DEMAND = "you lower the alarm"
TWIST = "the pillow walks free—it was the mastermind all along"


def compose_line() -> str:
    """Assemble the single line and enforce the 1-280 character gate."""
    line = f"{OPENING}: {CONCESSION}, {DEMAND}, and {TWIST}."
    assert "\n" not in line, "entry must be one line"
    assert 1 <= len(line) <= 280, f"gate: {len(line)} chars, need 1-280"
    assert line.strip(), "entry must not be only whitespace"
    assert line == line.strip(), "no leading/trailing whitespace"
    line.encode("utf-8")
    return line


def main() -> None:
    line = compose_line()
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)} chars to {output_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
