[![make.fun](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)
[![rank](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/seviragrup45/one-percent-last-line/rank.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4/leaderboard)
[![reward](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/seviragrup45/one-percent-last-line/reward.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)

# One Percent, One Last Line

> Wait—I'm blacking out at 1% with 6 minutes left on your garlic bread! Tell the smoke alarm to take over; it's the one at 100%.

## How `main.py` works

`main.py` uses only the Python standard library (Python 3.13 compatible, no network access). It defines the final entry in `FINAL_LINE`, checks UTF-8 validity, single-line format, non-whitespace content, and the 1–159 character limit via `assert_gate()`, then writes the line to `/output/entry.txt` (creating `/output` if needed) via `emit_entry()`.

## How to run

```bash
python3 main.py
```

This writes the competition entry to `/output/entry.txt`.
