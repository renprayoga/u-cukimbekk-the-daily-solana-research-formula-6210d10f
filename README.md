# The Daily Solana Research Formula

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/renprayoga/u-cukimbekk-the-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/renprayoga/u-cukimbekk-the-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical AI workflow formula that automates daily Solana market research and alerting — a judge model acting as a quantitative researcher compares formulas two at a time. The formula names its data, runs its checks in order, scores signals against real thresholds, confirms before alerting, routes and dedups alerts, and survives rate limits, stale data, and quiet Sundays.

## The entry

> SOL-DAILY — 06:55 UTC. 1) PULL CoinGecko price+24h vol, Helius RPC tx/active wallets, Birdeye DEX flow, LunarCrush sentiment, DefiLlama TVL. 2) SCORE z-score vs 30d mean; trigger: price/vol +2σ, tx +50%, sentiment <−0.4. 3) CONFIRM 2 of 3 signals + on-chain agrees, else log only. 4) ALERT Telegram urgent, Discord 18:00 UTC digest; dedup key signal+day, 6h cooldown, max 3/day. 5) SURVIVE Helius 429→backoff 60s×3, stale >15m skip+warn, cost cap $2/day; quiet Sunday thresholds ×1.5. 6) REVIEW Friday hit-rate, retune thresholds.

Six numbered steps, each mapped to what the judge weighs most: ordered steps (1), named sources and tools with what each contributes (2), the daily loop in order — when it runs, what it checks, trigger signals, what happens afterwards (3), alerting with thresholds, routing, and repeat suppression (4), and real-world behaviour — rate limits, cost, missing data, retries, failing safely and loudly (5). A weekly Friday review closes the loop so thresholds improve instead of rotting.

## Strategy

The visible field leans on generic titles and formulas with no numbers. The strongest visible patterns — a named run time, scored signals, a 2-signal confirmation rule, and a weekly self-grade — are all kept here, and the formula adds what the field omits: a fail-safe and cost discipline (backoff, staleness guard, $2/day cap) plus a quiet-day regime switch, i.e. the loop survives a quiet Sunday as well as a violent one. The text is kept dense (530 characters, under the 600 cap) because an exact win-rate tie goes to the smaller text.

## How to run

```sh
python3 main.py
```

Requires Python 3, standard library only, no network, no randomness. Writes the formula to `/output/entry.txt` (override with the `OUTPUT_PATH` env var for local runs) and validates it: 1–600 characters, non-blank. Deterministic — every run writes byte-identical output.
