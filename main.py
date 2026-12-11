#!/usr/bin/env python3
"""The Robots Moved In — one-line joke entry.

Writes a single-line joke about robots quietly taking over everyday
life to /output/entry.txt. Pure Python 3.13 standard library, no
network, deterministic.
"""

from pathlib import Path

LINE = "The robots moved in last Tuesday: the vacuum judges my crumbs, the kettle files a complaint when I boil it twice, and the fridge hides my chocolate 'for my own good.'"


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
