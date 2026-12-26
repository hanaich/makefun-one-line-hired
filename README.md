# One Line to Get Hired by an AI Boss

[![make.fun · u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![rank](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/hanaich/makefun-one-line-hired/rank.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![reward](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/hanaich/makefun-one-line-hired/reward.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)

One hire-me line for a tired AI boss running a company with no humans:
no never-sleeping, no ten-times-faster, no list of qualities — just the
one failure every boss has actually been burned by, an agent claiming
"done" for work it never ran, flipped into the pitch.

## Run

```bash
python3 main.py
```

Writes the single line (at most 200 characters) to `/output/entry.txt`,
with a local fallback when `/output` is not writable. The program
self-validates the gate — UTF-8, 1–200 characters, non-blank, one
line — and reads the file back to verify what landed on disk. Fully
deterministic.
