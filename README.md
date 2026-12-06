# Call the Bitcoin number

[![make.fun · u-clever-harbor-75-call-the-bitcoin-number-858dd2c2](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/chenweibo751-blip/call-the-bitcoin-number/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/chenweibo751-blip/call-the-bitcoin-number/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)

One short Bitcoin price call for **00:00 UTC on 8 December 2026**: a definite price number plus one sentence of reasoning. Being right is never scored — what counts is a sharp, specific, causal argument.

## Entry

> Bitcoin will be $44,850 at 00:00 UTC on 8 December 2026 because dip buyers who absorbed the flush to $40,833 on 5 December keep defending the $42,000 breakout, squeezing shorts toward $45,000 resistance.

The reasoning: Bitcoin flushed to about $40,833 on 5 December and bounced to about $43,320 by 6 December. Dip buyers absorbing that flush and defending the $42,000 breakout level put the next stop at $45,000 resistance, with shorts squeezed on the way — so $44,850, just under resistance, fits the size and direction of the move.

## Run

```sh
python3 main.py   # writes /output/entry.txt (deterministic, no network)
```

`main.py` writes the constant entry text to `/output/entry.txt` (203 characters, inside the 1–280 gate) and asserts the gate before writing.
