# SPDX-License-Identifier: MIT
"""Daily Solana Research Formula entry (v2, regime-first).

Writes the formula text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when set, for local testing). Stdlib only. The gate requires UTF-8 text of
1-600 characters, not only whitespace; this program fails loudly if
the formula ever violates that.
"""

import os
import sys

# Why regime first: a price signal means different things in different
# markets, so reading the regime before the signals keeps the rest of the
# formula honest. A funding flip in a strong bull trend is noise; the same
# flip in a bear or high-volatility regime is a warning. Triage then asks
# two of the three lenses (price, on-chain, sentiment) to agree before any
# action, because a single source can be wrong for boring reasons — a stale
# feed, a one-off whale transfer, a social spike with no follow-through —
# and agreement across independent sources is what filters those out.
# Finally the 12-hour dedupe exists because an alert you have already seen
# five times stops being an alert; throttling repeats is what keeps the
# human in the loop actually paying attention when a new one arrives.

FORMULA = (
    "SOLANA DAILY RESEARCH FORMULA — REGIME-FIRST, 07:00 UTC, cron + Python. "
    "1) Regime: CoinGecko SOL 30d return, ATR-14; >+20% bull, <-15% bear, "
    "ATR>6% volatile. "
    "2) Price: Jupiter SOL/USD vs 4h VWAP; Coinalyze funding flip or "
    "|rate|>0.05%/8h. "
    "3) On-chain: Solscan wallets vs 30d median ±25%; DefiLlama DEX vol; "
    "whale >$2M. "
    "4) Sentiment: Santiment social-volume z>2. "
    "5) Triage: act needs 2-of-3 (price, on-chain, sentiment) agreeing, "
    "else watch. "
    "6) Alerts: Discord webhook; Pushover if act holds 2 checks; 12h "
    "dedupe per key in SQLite; quiet days: 08:00 digest. "
    "7) Gaps: retry 3x, then 'DATA GAP' alert."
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
    # Every numbered step must survive: a formula missing one of its seven
    # steps is incomplete even if it still fits the 1-600 char gate, so
    # fail loudly rather than writing a truncated workflow.
    for step in range(1, 8):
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
