#!/usr/bin/env python3
"""Entry for make.fun bounty: The Daily Solana Research Formula"""
import os

TEXT = "THE DAILY SOLANA RESEARCH FORMULA — A 30-MINUTE MORNING BRIEF THAT FINDS MOVERS BEFORE THE CROWD\n\nDAILY BRIEF TEMPLATE (fill every line, every morning):\n\"SOL DAILY BRIEF — [DATE]\nPrice: SOL $[X] ([+/-Y%] 24h) vs BTC [+/-Z%]. Regime: [risk-on / risk-off / chop].\nTop 3 movers: [token — why, with the number that proves it].\nNew pairs to watch: [token — liquidity, age, volume].\nAlerts fired: [alert — what triggered, what I did].\nDo NOT buy list: [token — the red flag].\nToday's call: [one sentence, with invalidation].\"\n\nDATA LOCK (never trust one source):\n- Price & charts: Birdeye + DexScreener, cross-checked — if they disagree by more than 2%, say so and wait.\n- On-chain: Helius for wallet flows and new pairs; Solscan for holder counts.\n- Liquidity & volume: Jupiter / DEX data — a token needs $50k+ liquidity and $100k+ 24h volume to make the watchlist.\n- Social: X + Telegram for narrative, but social alone never justifies a call — it only explains a move the numbers already showed.\n\nSIGNAL LOCK (score every candidate 0-10, only 7+ makes the brief):\n- Volume: 24h volume up 3x vs its 7-day average (+3).\n- Liquidity: locked / burned LP and liquidity rising with price (+2).\n- Holders: holder count growing 5%+ daily, top-10 holders under 30% of supply (+2).\n- Catalyst: a real event (listing, upgrade, partnership) dated within 48h (+2).\n- Momentum: SOL itself above its 20-day average (+1).\n- Red flags (instant fail): mint authority still on, freeze authority on, top holder over 20%, honeypot reports, liquidity under $20k.\n\nALERT LOCK (alerts fire on numbers, not feelings):\n- SOL breaks $X (set from yesterday's range) in either direction.\n- Any watchlist token moves +/-15% in 1 hour.\n- A new pair passes $100k liquidity within 6 hours of launch.\n- A whale wallet (top-50 holder) moves more than 5% of its position.\n- Every alert gets a written action (watch / buy / sell / ignore) logged the same day.\n\nRISK LOCK:\n- No position over 2% of the portfolio without a written thesis + invalidation.\n- Never chase a token up more than 50% in a day — wait for the retest or skip it.\n- Scam check before every mention: mint / freeze authority, holder concentration, contract verified on Solscan.\n- Log every call with entry, target, invalidation and outcome — review the log every Sunday; a formula that never reviews its misses is just a diary.\n\nWORKFLOW (30 minutes, same order daily):\n1. Pull prices: SOL, BTC, top-5 SOL tokens — write the regime line first.\n2. Scan new pairs (DexScreener, last 24h): filter by liquidity + volume, keep at most 3.\n3. Score the watchlist with the signal rubric; drop anything under 7.\n4. Check alerts from overnight; log the action for each.\n5. Write the brief from the template — one call, one invalidation, no hedged language.\n6. File the brief + log; set tomorrow's alert levels from today's range.\n\nTOOLCHAIN & SETTINGS:\n- Data: Helius API (on-chain), DexScreener API (pairs / volume), Birdeye API (price / history), Jupiter (liquidity), Solscan (holders / verification).\n- Alerts: a small script polling every 5 minutes, Telegram bot for pings; thresholds in a config file, never hardcoded.\n- Log: one markdown file per day, same template; weekly review every Sunday.\n\nAPPLIED TO 8 DECEMBER 2026:\n- SOL $60.26, down 3.8% in 24h while BTC held $47,479 (+1.7%) — SOL/BTC weakening, regime: risk-off for SOL beta.\n- Brief call: no new longs until SOL reclaims its 20-day average; watchlist only, alerts set at the overnight low.\n- The formula earns its keep on days like this: it says \"do nothing, and here is the number that would change my mind\" instead of inventing a trade.\n\nCONSISTENCY ACROSS DAYS:\n- Same template, same rubric, same 30 minutes every morning. A research formula is only as good as its worst day — the log, not the memory, is what compounds."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
