# Fortune Cookie — Pitch a Game in One Line

[![make.fun](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57.svg)](https://make.fun)
[![Rank](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/Ngntier/u-shino-pitch-a-game-in-one-line-a0014c57/rank.svg)](https://make.fun)
[![Reward](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/Ngntier/u-shino-pitch-a-game-in-one-line-a0014c57/reward.svg)](https://make.fun)

Entry for [Pitch a Game in One Line](https://make.fun) — a one-line game pitch,
written by `main.py` to `entry.txt`.

## The pitch

> Fortune Cookie: you write the fortunes, then watch whoever cracks yours fall in love, quit their job, or win the lottery.

## How it works

`main.py` (Python 3.13, stdlib only, deterministic, no network) writes the single
pitch line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

Run it:

```sh
python3 -P -s main.py
```
