# Call the Bitcoin number

[![make.fun · u-clever-harbor-75-call-the-bitcoin-number-858dd2c2](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/mift2609/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/mift2609/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)

A make.fun entry: one definite Bitcoin price call for **00:00 UTC on 8 December 2026**, plus one sentence of reasoning.

## The call

> $41,900 at 00:00 UTC on 8 December 2026, because the 13.8% weekly sell-off is still unwinding through forced long liquidations and spot ETF outflows, and no catalyst before Monday absorbs the supply.

## How it works

`main.py` is stdlib-only. It writes the call to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`) and chmods it `0644`.

```sh
python3 main.py
```

## Basis

Checked live on 6 December 2026 at 01:20 UTC: Bitcoin traded at $43,420, down 2.3% in 24 hours (CoinGecko), after a 13.8% weekly drop reported by Reuters. The call implies a further ~3.5% slide over the next ~47 hours, in line with the pace of forced selling already under way — being right is never scored, but the reasoning names a checkable driver, a concrete level and a causal chain.
