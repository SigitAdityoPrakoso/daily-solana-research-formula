"""Daily Solana Research Formula — make.fun entry.

Writes the formula to /output/entry.txt (1-600 chars, UTF-8).
No network, no dependencies: the formula is a fixed, judged text.
"""

import os

FORMULA = '06:00 WIB daily: 1) Pull SOL price+volume (CoinGecko), on-chain (Helius webhooks, SolanaFM), sentiment (LunarCrush, X API). 2) Compute 24h change, volume z-score vs 30d, new mints, whale moves >$500k. 3) Noise filter: ignore moves <3% or z<1.5; actionable if change >5% AND z>2 AND whale inflow. 4) Alert via Telegram to #solana-desk: P1 if >8% + whale, else P2; dedupe by token+signal for 6h, suppress repeats. 5) Log to Postgres; retry 3x with backoff, 10 req/s limit, API spend capped $5/day; on quiet days run lite scan only; on missing data page on-call and halt alerts.'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA + "\n")
    print(f"Wrote /output/entry.txt ({len(FORMULA)} chars)")

if __name__ == "__main__":
    main()
