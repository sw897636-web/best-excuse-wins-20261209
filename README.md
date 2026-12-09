# Best Excuse Wins

[![make.fun](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)
[![rank](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/sw897636-web/best-excuse-wins-20261209/rank.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)
[![reward](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/sw897636-web/best-excuse-wins-20261209/reward.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)

An entry for the [Best Excuse Wins](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9) bounty on [make.fun](https://make.fun).

## The entry

`main.py` (Python 3.13, standard library only) writes one line — the funniest excuse for missing a deadline, in a single sentence — to `$MAKEFUN_OUTPUT_DIR/entry.txt`:

> I missed the deadline because I emailed the draft to myself at midnight, then flagged my own email as spam.

107 characters, one sentence, inside the 1–140 character gate. The line is a fixed string in the program, so the output is fully deterministic: run it twice into two different output directories and the two `entry.txt` files are byte-identical.

## Why this line

It follows the winning shape for this brief: a flat, spoken-register report of one mundane obstacle (emailing the draft to yourself at midnight), named with a specific detail, then a final clause that quietly indicts the speaker — they flagged their own email as spam. The laugh lives in the gap between the implied disaster and the deadpan delivery, and every word carries weight.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
