# SPDX-License-Identifier: MIT
"""Daily Solana Research Formula entry (v3, flow-first).

Writes the formula text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when set, for local testing). Stdlib only. The gate requires UTF-8 text of
1-600 characters, not only whitespace; this program fails loudly if
the formula ever violates that.
"""

import os
import sys

# Why flow first: price follows money, not the other way round. ETF
# inflows, funding and open interest show where capital is actually
# moving before the chart confirms it, so reading flows first keeps the
# formula ahead of the price instead of narrating it afterwards. Each
# hot signal then earns exactly one point, and the score — not a gut
# feeling — picks the single action: BUY with a fixed 2% risk, HOLD, or
# SELL half. One decision, one size, no second-guessing at the desk.
# Alerts are tiered by that decision (instant for BUY/SELL, digest for
# HOLD) with a 6-hour dedupe, so the human only hears from the pipeline
# when there is something to do. On failure the pipeline reuses the last
# good values, backs off, and pages loudly instead of going silent.

FORMULA = (
    "SOLANA DAILY RESEARCH FORMULA — FLOW-FIRST, 07:00 UTC, cron + Python. "
    "1) Flows: Farside SOL ETF net flow; Coinglass funding + OI; inflow "
    ">$10M or OI +15% = hot. "
    "2) Price: Binance SOL/USDT breaks 20d high/low; volume >1.5x 30d avg confirms. "
    "3) On-chain: Solscan active wallets vs 30d median; DefiLlama DEX vol "
    "±25%. "
    "4) Score: +1 per hot signal; ≥2 BUY 2% risk, 1 HOLD, 0 SELL half. "
    "5) Alerts: Telegram bot; BUY/SELL instant, HOLD/quiet day in 08:00 digest; 6h "
    "dedupe per key in SQLite. "
    "6) Gaps: reuse last good data, retry 3x 60s backoff, then 'DATA GAP' "
    "page; CoinGecko free tier, cost <$2/day."
)


def main() -> int:
    text = FORMULA.strip()
    if not (1 <= len(text) <= 600):
        print(f"gate fail: entry is {len(text)} chars, must be 1-600", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: entry is only whitespace", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises on non-UTF-8
    # Every numbered step must survive: a formula missing one of its six
    # steps is incomplete even if it still fits the 1-600 char gate, so
    # fail loudly rather than writing a truncated workflow.
    for step in range(1, 7):
        marker = f"{step})"
        if marker not in text:
            print(f"gate fail: formula is missing step {marker}", file=sys.stderr)
            return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {out_path}: {len(text)} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
