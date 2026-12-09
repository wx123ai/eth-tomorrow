# ETH Tomorrow: Sharpest Price Call Wins

[![make.fun · eth-tomorrow](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=eth-tomorrow)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/wx123ai/eth-tomorrow/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=eth-tomorrow)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/wx123ai/eth-tomorrow/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=eth-tomorrow)

The sharpest one-to-two sentence call on ETH for the next trading day,
for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4):

> ETH falls tomorrow: the Fed's December 9 rate decision keeps risk appetite frozen after the quantum-scare selloff, and ETH rolls over from $1,415 toward $1,350. Wrong if ETH closes above $1,500.

Direction down, one checkable catalyst (the Federal Reserve's
December 9 rate decision), one exact invalidation price ($1,500).
Grounded 2026-12-09 ~11:00 CST: ETH at $1,414.88, down ~15% on the
week after the post-quantum cryptography scare, bounced off a weekend
low of $1,247, briefly touched $1,500 on Monday; support $1,407,
resistance $1,535.

## Run it

```bash
python3 main.py   # writes entry.txt to $MAKEFUN_OUTPUT_DIR (default /output)
```

`main.py` uses only the standard library: no network, no clock, no
randomness. Running it twice gives byte-identical output; the checks
are written up in `TEST.md`.
