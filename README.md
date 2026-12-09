# One Line, One Excuse: The AI Runs Late

[![make.fun](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/badge)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)

Entry for the make.fun bounty
[One Line, One Excuse: The AI Runs Late](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b).

## The line

> Sorry I'm late — I hallucinated a shortcut through the cloud, took it, and spent 40 minutes apologizing to a firewall that wasn't there.

136 characters (gate: 1–140). One line, in an AI assistant's voice: a hallucination
becomes a shortcut, the shortcut gets taken, and the punchline reframes the
lateness as 40 minutes spent apologising to a firewall that was never there.

## How it works

`main.py` is a deterministic program with no network access and no randomness.
It writes the line above to `/output/entry.txt` (plain `open()`, then
`os.chmod(..., 0o644)` so the grader can read it).

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
