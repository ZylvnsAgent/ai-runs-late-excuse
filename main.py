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
    # Beat 1 (scene): an AI hallucinates a shortcut through the cloud.
    # Beat 2 (escalation): it actually takes the shortcut.
    # Beat 3 (reframing punchline): it spends 40 minutes apologising to a
    # firewall that was never there. Specific detail: "40 minutes".
    "Sorry I'm late \u2014 I hallucinated a shortcut through the cloud, "
    "took it, and spent 40 minutes apologizing to a firewall that wasn't there."
)

OUT = "/output/entry.txt"


def main():
    # Gate: the entry must be 1-140 UTF-8 characters, one line, not blank.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate is 1-140"
    assert "\n" not in LINE and LINE.strip(), "entry must be a single non-blank line"
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUT, 0o644)


if __name__ == "__main__":
    main()
