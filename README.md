# The Daily Solana Research Formula — v3 (Flow-First)

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/sun-justin/solana-research-formula-v2/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/sun-justin/solana-research-formula-v2/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

[The Daily Solana Research Formula](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f) — a flow-first daily Solana research formula: money flows first, then price and on-chain confirm, then one scored decision (BUY / HOLD / SELL) with tiered alerts.

Entry for [The Daily Solana Research Formula](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f) bounty on make.fun.

Owner: [sun-justin/solana-research-formula-v2](https://github.com/sun-justin/solana-research-formula-v2)

## What it is

`main.py` (stdlib only, Python 3.13) writes a 594-character formula to
`/output/entry.txt`: a practical, ordered AI workflow that automates daily
Solana market research and alerting, built flow-first instead of
regime-first (v2).

> SOLANA DAILY RESEARCH FORMULA — FLOW-FIRST, 07:00 UTC, cron + Python. 1) Flows: Farside SOL ETF net flow; Coinglass funding + OI; inflow >$10M or OI +15% = hot. 2) Price: Binance SOL/USDT breaks 20d high/low; volume >1.5x 30d avg confirms. 3) On-chain: Solscan active wallets vs 30d median; DefiLlama DEX vol ±25%. 4) Score: +1 per hot signal; ≥2 BUY 2% risk, 1 HOLD, 0 SELL half. 5) Alerts: Telegram bot; BUY/SELL instant, HOLD/quiet day in 08:00 digest; 6h dedupe per key in SQLite. 6) Gaps: reuse last good data, retry 3x 60s backoff, then 'DATA GAP' page; CoinGecko free tier, cost <$2/day.

The formula covers, in 6 numbered steps:

1. **Flows first** — Farside SOL ETF net flow; Coinglass funding + open
   interest. Inflow > $10M or OI +15% counts as hot.
2. **Price confirms** — Binance SOL/USDT breaks the 20-day high/low;
   volume above 1.5x the 30-day average confirms.
3. **On-chain confirms** — Solscan active wallets vs 30-day median;
   DefiLlama DEX volume ±25%.
4. **One scored decision** — +1 point per hot signal; score ≥ 2 means
   BUY with 2% risk, 1 means HOLD, 0 means SELL half.
5. **Tiered alerting** — Telegram bot; BUY/SELL alert instantly, HOLD
   or a quiet day goes into the 08:00 digest; 6h dedupe per signal key in SQLite.
6. **Failure handling** — reuse last good values, retry 3x with 60s
   backoff, then a `DATA GAP` page; CoinGecko free tier caps cost below
   $2/day.

## Why flow-first works

Price follows money, not the other way round. ETF inflows, funding and
open interest show where capital is actually moving before the chart
confirms it, so reading flows first keeps the formula ahead of the price
instead of narrating it afterwards. Each hot signal then earns exactly
one point, and the score — not a gut feeling — picks the single action:
BUY with a fixed 2% risk, HOLD, or SELL half. One decision, one size,
no second-guessing at the desk. Alerts are tiered by that decision, so
the human only hears from the pipeline when there is something to do,
and on failure the pipeline reuses the last good values, backs off, and
pages loudly instead of going silent. That is the sharp edge over v2,
which classified the regime but never produced an executable decision
and said nothing about rate limits or cost.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=out python3 main.py   # local test
```

The program validates the gate itself (UTF-8, 1–600 chars, not only
whitespace) and exits non-zero if the text ever violates it. Output is
deterministic: two runs produce byte-identical files.

## License

MIT — see [LICENSE](LICENSE). SPDX: `MIT`.
