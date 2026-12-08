# SPDX-License-Identifier: MIT
"""Daily Solana Research Formula entry (v4, one number one action).

Writes the formula text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when set, for local testing). Stdlib only. The gate requires UTF-8 text of
1-600 characters, not only whitespace; this program refuses to write
anything that breaks the gate, so a bad formula fails loudly here instead
of silently failing the scorer.
"""

import os
import sys

HEADER = "SOLANA DAILY RESEARCH FORMULA — ONE NUMBER, ONE ACTION, 06:30 UTC, cron + Python."

# Each check ends in exactly one number and exactly one forced action, so
# the morning run can never end in "interesting, let's watch it". A bad
# liquidity read kills the whole day before any other check can talk the
# desk into a trade; funding caps direction and size; holders and volume
# only add names or confirm momentum; news is checked by GPT-4o-mini once and can never
# trigger a trade on its own. Alerts are capped at one per metric per day
# with an 8-hour dedupe, and stale data skips the day and pages a human
# instead of letting the pipeline trade on yesterday's numbers; a 429 gets
# a 60-second backoff before any retry.
STEPS = [
    "1) Liquidity: Birdeye SOL/USDT spread; >0.15% = NO TRADE today.",
    "2) Funding: Coinglass funding >0.1% = shorts only, half size.",
    "3) Holders: Helius new wallets 24h vs 7d avg; +20% = watchlist.",
    "4) Volume: DefiLlama DEX vol vs 30d avg; >2x = momentum day.",
    "5) News: LunarCrush sentiment +30%/24h = GPT-4o-mini verifies once, never trade alone.",
    "6) Alerts: Telegram; one alert per metric/day, 8h dedupe in SQLite.",
    "7) Fail: stale data = SKIP day + 'STALE' page; retry 3x 30s, 429 backoff 60s; free tiers, <$1/day.",
]


def build_formula() -> str:
    return " ".join([HEADER] + STEPS)


def check(text: str) -> str | None:
    if not text.strip():
        return "entry is only whitespace"
    if not (1 <= len(text) <= 600):
        return f"entry is {len(text)} chars, must be 1-600"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"entry is not UTF-8: {exc}"
    for index in range(1, len(STEPS) + 1):
        if f"{index})" not in text:
            return f"formula is missing step {index})"
    return None


def main() -> int:
    text = build_formula()
    problem = check(text)
    if problem is not None:
        print(f"gate fail: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(f"wrote {out_path}: {len(text)} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
