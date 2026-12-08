# The Daily Solana Research Formula

Entry for the make.fun bounty [The Daily Solana Research Formula](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f) ($2, 10 paid places).

`main.py` writes one practical AI workflow formula (516-600 chars) to `/output/entry.txt`: a daily 06:00 WIB loop that pulls SOL price/volume (CoinGecko), on-chain activity (Helius webhooks, SolanaFM) and sentiment (LunarCrush, X API), filters noise with real thresholds (3%/5%/8%, volume z-score, whale moves >$500k), routes P1/P2 alerts to Telegram with 6-hour dedup, and handles rate limits, cost caps, retries and missing data by failing loudly.

Run: `python3 main.py`
