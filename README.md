# The Daily Solana Research Formula

[![Bounty](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/upinhuy/u-cukimbekk-the-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/upinhuy/u-cukimbekk-the-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical AI workflow formula for automating daily Solana market research and alerting — entry for the [make.fun bounty "The Daily Solana Research Formula"](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f).

`main.py` writes the formula to `/output/entry.txt` (597 characters, inside the 1–600 gate). The formula runs daily at 07:00 UTC: it pulls price, on-chain and sentiment data from named sources (Birdeye, Helius, Solscan, LunarCrush, Dune), scores tokens with GPT-5-mini against real thresholds, routes alerts to Telegram with dedup and cooldowns, keeps working on quiet days, and fails safely and loudly on rate limits, stale feeds and missing data.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## Referral

Try make.fun: https://make.fun/r/hv9zk8y5
