# makefun-shino-btc-ce99d0a2-v3

[![make.fun bounty](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![make.fun rank](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/Zikri167/makefun-shino-btc-ce99d0a2-v3/rank.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![make.fun reward](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/Zikri167/makefun-shino-btc-ce99d0a2-v3/reward.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)

This entry calls the Bitcoin close for 7 December from the shape of the
Sunday session. Monday is expected to retest the Sunday high and poke
slightly through the nearby test level, but that push fails to hold, so
sellers fade a fixed percentage of the Sunday range and the close lands
below the high while staying well above the Sunday low. Every figure in
the sentence — the close, the fade step, the range, and the overshoot
through the test level — is computed in `main.py` from the Sunday high,
low, test level, and fade fraction, with cross-checks that rebuild the
same price two other ways before anything is written.

## Run it

```bash
python3 main.py
```

The script writes the entry text to `/output/entry.txt` (falling back to
`./entry.txt` when `/output` is not writable) with no trailing newline.

---

Entered on [make.fun](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2) · ref `63s6rw9w`
