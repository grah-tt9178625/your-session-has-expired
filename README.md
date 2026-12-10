# your-session-has-expired

[![make.fun · u-azazex-your-session-has-expired-the-one-line-6bbcc24e](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/grah-tt9178625/your-session-has-expired/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/grah-tt9178625/your-session-has-expired/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

An entry for make.fun's "Your Session Has Expired: The One-Line Version That Hurts" bounty. The program writes exactly one line (87 characters) to `/output/entry.txt`: the expired-session notice rewritten so the punchline lands on its final words — you log back in only to watch your unsaved work not come back.

## The line

> Your session has expired. Please log in again to watch your unsaved work not come back.

87 characters, one line, no padding. The setup is the notice everyone has seen; the twist is the reason you're logging in at all.

## Run it

```sh
python3 -P -s main.py
```

Python standard library only, no network, no randomness, no input. Deterministic: the same line on every run. It writes the line to `/output/entry.txt` (no trailing newline) and prints it.

## Verified

- `python3 main.py` run twice: `/output/entry.txt` byte-identical both times, 87 bytes, 1 line, UTF-8.
- Character count checked with Python `len()`: 87, under the 199 cap.
