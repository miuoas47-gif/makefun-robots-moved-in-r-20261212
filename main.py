#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke.

A single deterministic joke about robot roommates who pay rent early,
vacuum in formation, and enforce the chore chart through the Wi-Fi
password after two skipped chore shifts. Running this file writes
the line to entry.txt in
MAKEFUN_OUTPUT_DIR (or /output when that variable is unset) and
prints it to stdout.
"""

import os
from pathlib import Path

LINE = (
    "My robot roommates pay rent early, vacuum in formation at 3 a.m., "
    "and changed the Wi-Fi password to 'humansWashDishes' after I "
    "skipped chores twice."
)


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> int:
    # The bounty asks for one line; keep it in the 110-170 character band.
    assert "\n" not in LINE
    assert 110 <= len(LINE) <= 170
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
