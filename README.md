# The Daily Solana Research Formula — v4 (One Number, One Action)

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/sun-justin/solana-research-formula-v2/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/sun-justin/solana-research-formula-v2/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

[The Daily Solana Research Formula](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f) — a one-number-one-action daily Solana research formula: every morning check ends in exactly one number and one forced action, so the run can never end in "interesting, let's watch it".

Entry for [The Daily Solana Research Formula](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f) bounty on make.fun.

Owner: [sun-justin/solana-research-formula-v2](https://github.com/sun-justin/solana-research-formula-v2)

## What it is

`main.py` (stdlib only, Python 3.13) writes a 586-character formula to
`/output/entry.txt`: a practical, ordered AI workflow that automates daily
Solana market research and alerting, built one-number-one-action instead
of flow-first (v3).

> SOLANA DAILY RESEARCH FORMULA — ONE NUMBER, ONE ACTION, 06:30 UTC, cron + Python. 1) Liquidity: Birdeye SOL/USDT spread; >0.15% = NO TRADE today. 2) Funding: Coinglass funding >0.1% = shorts only, half size. 3) Holders: Helius new wallets 24h vs 7d avg; +20% = watchlist. 4) Volume: DefiLlama DEX vol vs 30d avg; >2x = momentum day. 5) News: LunarCrush sentiment +30%/24h = GPT-4o-mini verifies once, never trade alone. 6) Alerts: Telegram; one alert per metric/day, 8h dedupe in SQLite. 7) Fail: stale data = SKIP day + 'STALE' page; retry 3x 30s, 429 backoff 60s; free tiers, <$1/day.

The formula covers, in 7 numbered steps:

1. **Liquidity gate** — Birdeye SOL/USDT spread; above 0.15% means NO
   TRADE for the whole day, before any other check can talk the desk
   into a position.
2. **Funding caps direction** — Coinglass funding above 0.1% means
   shorts only, at half size.
3. **Holders add names** — Helius new wallets in 24h vs the 7-day
   average; +20% adds a token to the watchlist.
4. **Volume confirms momentum** — DefiLlama DEX volume vs the 30-day
   average; above 2x marks a momentum day.
5. **News never trades alone** — LunarCrush sentiment up 30% in 24h
   gets one GPT-4o-mini verification and can never trigger a trade by
   itself.
6. **Capped alerting** — Telegram; one alert per metric per day, with
   an 8-hour dedupe per key in SQLite.
7. **Fail safely and loudly** — stale or missing data means SKIP the
   day plus a `STALE` page; retry 3x at 30s, 60s backoff on a 429;
   free tiers only, under $1/day.

## Why one number, one action works

v3 scored hot signals and let a total pick the action, which still left
room for "hot, but let's wait". v4 removes that room: each check produces
exactly one number and exactly one forced action, and the first check —
liquidity — can kill the entire day before price, narrative, or funding
gets a vote. A desk can run this in five minutes every morning because
there is nothing left to interpret at the end: NO TRADE, shorts only,
watchlist, momentum day, or skip. Alerts are capped so the human only
hears from the pipeline once per metric per day, and a data gap pages
loudly instead of letting the pipeline trade on yesterday's numbers.
That is the sharp edge over v3, which never gated the day on liquidity
and never named a model or a rate-limit response.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=out python3 main.py   # local test
```

The program validates the gate itself (UTF-8, 1–600 chars, not only
whitespace, all 7 steps present) and exits non-zero if the text ever
violates it. Output is deterministic: two runs produce byte-identical
files.

## License

MIT — see [LICENSE](LICENSE). SPDX: `MIT`.
