#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse.

The whole entry is a single text message to the boss, written after
waking up two hours late. It has to land in one breath: an honest
confession, a cause everyone recognises, and a punchline that makes
the lateness sound almost like an achievement.

Competition limits honoured here:
  * at most 25 words
  * between 1 and 180 UTF-8 characters, not only whitespace
  * written to /output/entry.txt (an optional first argument may
    override the path, which is how the entry is verified locally)
"""

import sys
from pathlib import Path

# 21 words, 114 characters. The alarm did its job; the sleeper
# out-negotiated it. Believable mechanism, ridiculous outcome.
EXCUSE = (
    "Sorry boss, I overslept two hours: my alarm rang, I negotiated "
    "in my sleep, and apparently I drive a hard bargain."
)

DEFAULT_OUTPUT = Path("/output/entry.txt")


def check(excuse: str) -> None:
    """Fail loudly rather than ship an entry outside the gate."""
    if not excuse.strip():
        raise ValueError("excuse must not be only whitespace")
    if not 1 <= len(excuse) <= 180:
        raise ValueError(f"excuse is {len(excuse)} characters, gate is 1-180")
    if len(excuse.split()) > 25:
        raise ValueError(f"excuse is {len(excuse.split())} words, limit is 25")


def main(argv: list[str]) -> int:
    output = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUTPUT
    check(EXCUSE)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
