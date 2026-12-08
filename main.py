#!/usr/bin/env python3
"""The Daily Solana Research Formula.

A practical AI workflow formula for automating daily Solana market
research and alerting. Writes the formula text to /output/entry.txt
(1-600 characters, per the competition gate).
"""

import os

ENTRY = (
    "DAILY SOLANA RESEARCH FORMULA (07:00 UTC): "
    "1) PULL Birdeye price/volume, Helius webhooks (new pairs, whale tx), "
    "Solscan holder deltas, LunarCrush sentiment, Dune DEX flows. "
    "2) SCORE with GPT-5-mini: momentum, liquidity, holder growth, rug flags; "
    "act only if score>=7/10, 24h vol>=$500k, liq>=$200k. "
    "3) ALERT Telegram #sol-alerts (buys) / #sol-watch (watchlist); "
    "dedupe mint+signal 6h, 1h cooldown, mute score<7; recheck 30m. "
    "4) QUIET DAYS: log all, digest Sun 18:00 UTC. "
    "5) Helius 429: backoff 60s x3; missing field: skip token, log gap; "
    "feed stale >15m: page PagerDuty; cap $5/day API; fail loud."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 600:
        raise SystemExit(f"entry length {len(text)} outside gate 1-600")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and re-check the gate on the bytes actually written.
    with open(path, "rb") as f:
        written = f.read().decode("utf-8")
    if written != text or not 1 <= len(written) <= 600:
        raise SystemExit("entry.txt failed read-back gate check")
    print(f"wrote {path}: {len(text)} chars, {len(text.encode())} bytes")


if __name__ == "__main__":
    main()
