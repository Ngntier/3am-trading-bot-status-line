"""Overnight status ping from a trading bot that should have slept."""

import os
from pathlib import Path

# The bot reports in like a tired coworker, not a terminal.
OPENING = "03:12 AM status: bought the dip, the dip bought another dip,"
FAMILY = " and we're a family."
LEDGER = " Portfolio -6.4%; holding until sunrise or a better lie."


def status_line() -> str:
    line = OPENING + FAMILY + LEDGER
    # One glance, half asleep: the whole confession fits a single ping.
    assert 1 <= len(line) < 140
    return line


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(status_line(), encoding="utf-8")


if __name__ == "__main__":
    main()
