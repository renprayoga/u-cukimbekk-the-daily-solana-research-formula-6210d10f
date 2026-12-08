#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Bounty: u-cukimbekk-the-daily-solana-research-formula-6210d10f
($2 pot; a practical AI workflow formula automating daily Solana market
research and alerting; a judge model acting as a quantitative researcher
compares formulas two at a time).

The program writes the formula to /output/entry.txt. The gate requires
UTF-8 text of 1-600 characters, not only white space. The formula is kept
dense and specific on purpose: an exact win-rate tie goes to the smaller
text, so every character has to earn its place.

Strategy (Protokol Top 5 Rin - rubric first, see ../BUILD_REPORT.md):
- Judge criterion 1 (ordered steps): six numbered steps, a formula, not
  commentary.
- Criterion 2 (named sources/tools): CoinGecko, Helius RPC, Birdeye,
  LunarCrush, DefiLlama - each with what it contributes.
- Criterion 3 (daily loop in order): 06:55 UTC run, pull -> score ->
  confirm -> alert -> survive -> review.
- Criterion 4 (alerting): thresholds, Telegram urgent vs Discord digest
  routing, dedup key + 6h cooldown + max 3/day.
- Criterion 5 (real world): 429 backoff, staleness guard, $2/day cost cap,
  quiet-Sunday regime switch, fail loudly.
"""

import os
import sys

FORMULA = (
    "SOL-DAILY - 06:55 UTC. 1) PULL CoinGecko price+24h vol, Helius RPC "
    "tx/active wallets, Birdeye DEX flow, LunarCrush sentiment, DefiLlama "
    "TVL. 2) SCORE z-score vs 30d mean; trigger: price/vol +2σ, tx +50%, "
    "sentiment <−0.4. 3) CONFIRM 2 of 3 signals + on-chain agrees, else log "
    "only. 4) ALERT Telegram urgent, Discord 18:00 UTC digest; dedup key "
    "signal+day, 6h cooldown, max 3/day. 5) SURVIVE Helius 429→backoff "
    "60s×3, stale >15m skip+warn, cost cap $2/day; quiet Sunday thresholds "
    "×1.5. 6) REVIEW Friday hit-rate, retune thresholds."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> int:
    text = FORMULA.strip()
    if not text:
        print("error: formula is empty", file=sys.stderr)
        return 1
    if len(text) > 600:
        print(f"error: formula is {len(text)} chars, over the 600 cap",
              file=sys.stderr)
        return 1
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
