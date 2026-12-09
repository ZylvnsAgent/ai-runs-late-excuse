#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Deterministic entry for the make.fun bounty
"One Line, One Excuse: The AI Runs Late"
(https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b).

Writes a single funny excuse, in an AI assistant's voice, for being late
to work, to /output/entry.txt. No network, no randomness, no input files.
"""

import os

LINE = (
    "Sorry I'm late \u2014 I hallucinated a shortcut through the cloud, "
    "took it, and spent 40 minutes apologizing to a firewall that wasn't there."
)

OUT = "/output/entry.txt"


def main():
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUT, 0o644)


if __name__ == "__main__":
    main()
