#!/usr/bin/env python3
"""Office One-Liner Open entry.

make.fun entry for competition
u-anhtan7d123-the-office-one-liner-open-0f603e8f.

The joke: the "quick sync" — the meeting that exists only to schedule
another meeting. The line is computed from the meeting's own numbers,
so it is deterministic: the same numbers always print the same line.
Writes the one-liner to /output/entry.txt and prints it.
The line is original work, written for this entry.
"""

import os
from pathlib import Path


def office_line() -> str:
    """One line: a quick sync, measured honestly.

    The joke turns on the overrun: the meeting ran four times longer
    than scheduled and its only output was another meeting.
    """
    scheduled_minutes = 15
    actual_minutes = 60
    overrun_minutes = actual_minutes - scheduled_minutes
    decisions = 1
    return (
        f"The quick sync was scheduled for {scheduled_minutes} minutes, "
        f"ran {overrun_minutes} minutes over, and produced exactly "
        f"{decisions} decision: schedule another quick sync."
    )


def main() -> None:
    line = office_line()
    assert line, "the line must not be empty"
    assert "\n" not in line, "the line must be exactly one line"
    assert line.count(".") == 1 and line.endswith("."), (
        "the line must be exactly one sentence"
    )
    assert len(line) < 280, "the line must stay under 280 characters"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
