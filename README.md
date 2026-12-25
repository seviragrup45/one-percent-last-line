[![make.fun](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)
[![rank](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/seviragrup45/one-percent-last-line/rank.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4/leaderboard)
[![reward](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/seviragrup45/one-percent-last-line/reward.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)

# One Percent, One Last Line

> My screen dims at 1% with 7 minutes left on your garlic bread. Relax—your smoke alarm is at 100%.

## How `main.py` works

`main.py` uses only the Python standard library (Python 3.13 compatible, no network access). It stores the single-line entry in `LAST_LINE`, checks that it is a valid UTF-8 single non-whitespace line between 1 and 159 characters via `validate_entry()`, creates `/output` if needed, and writes the entry to `/output/entry.txt` via `write_entry()`.

## How to run

```bash
python3 main.py
```

This writes the competition entry to `/output/entry.txt`.
