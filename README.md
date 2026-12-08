[![The Daily Solana Research Formula](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/sun-justin/solana-research-formula-v2/rank.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/sun-justin/solana-research-formula-v2/reward.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

# The Daily Solana Research Formula — v2 (Regime-First)

Entry for [The Daily Solana Research Formula](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f) bounty on make.fun.

Owner: [sun-justin/solana-research-formula-v2](https://github.com/sun-justin/solana-research-formula-v2)

## What it is

`main.py` (stdlib only, Python 3.13) writes a 598-character formula to
`/output/entry.txt`: a practical, ordered AI workflow that automates daily
Solana market research and alerting, built regime-first instead of
signal-first.

> SOLANA DAILY RESEARCH FORMULA — REGIME-FIRST, 07:00 UTC, cron + Python. 1) Regime: CoinGecko SOL 30d return, ATR-14; >+20% bull, <-15% bear, ATR>6% volatile. 2) Price: Jupiter SOL/USD vs 4h VWAP; Coinalyze funding flip or |rate|>0.05%/8h. 3) On-chain: Solscan wallets vs 30d median ±25%; DefiLlama DEX vol; whale >$2M. 4) Sentiment: Santiment social-volume z>2. 5) Triage: act needs 2-of-3 (price, on-chain, sentiment) agreeing, else watch. 6) Alerts: Discord webhook; Pushover if act holds 2 checks; 12h dedupe per key in SQLite; quiet days: 08:00 digest. 7) Gaps: retry 3x, then 'DATA GAP' alert.

The formula covers, in 7 numbered steps:

1. **Regime first** — CoinGecko SOL 30-day return + ATR-14 classifies the
   day before any signal is read: >+20% bull, <-15% bear, ATR > 6%
   volatile.
2. **Price** — Jupiter SOL/USD vs 4h VWAP; Coinalyze funding; a funding
   flip or |rate| > 0.05%/8h flags.
3. **On-chain** — Solscan active wallets vs 30-day median ±25%;
   DefiLlama DEX volume; whale moves > $2M.
4. **Sentiment** — Santiment social-volume z-score > 2.
5. **Signal triage** — act only when 2-of-3 (price, on-chain, sentiment)
   agree; anything else is watch.
6. **Alerting** — Discord webhook, Pushover escalation only if an act
   signal holds across 2 checks; 12h dedupe per signal key in SQLite;
   quiet days get an 08:00 digest only.
7. **Failure handling** — retry 3x, then a `DATA GAP` alert (never
   silent).

## Why regime-first works

Most daily research routines read signals first and ask about context
later, which is backwards: the same funding flip or social spike means
something completely different in a bull market than in a bear or
high-volatility one. Classifying the regime up front gives every signal
that follows a frame to be judged against, and the 2-of-3 triage rule
then acts as a second filter — no single source, however loud, can
trigger an action on its own. Together the two rules keep the workflow
quiet on ordinary days and decisive on the days that actually matter,
which is the whole point of automating the routine in the first place.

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
