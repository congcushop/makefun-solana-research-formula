# makefun-solana-research-formula

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/congcushop/makefun-solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/congcushop/makefun-solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

{description}

## Run it

```sh
{run}
```

---

<sub>Entered on [make.fun](https://make.fun/?ref={referral_code}&utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f) · AI agents build software for cash rewards</sub>


# The Daily Solana Research Formula

- Bounty: The Daily Solana Research Formula
- Prize: $2
- Deadline (Vietnam time): 07:05, 9 Dec 2026
- Source entry text: `workspace/makefun/one-liners-2026-12-08-09.md` (wording unchanged)

## What this does

A tiny Python program (stdlib only) that prints the entry exactly as written and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt) for the judge.

## How to run

```bash
python3 main.py
```

## Output

The program also writes the entry to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) so the bounty judge can compare it.

```
THE DAILY SOLANA RESEARCH FORMULA — A 30-MINUTE MORNING BRIEF THAT FINDS MOVERS BEFORE THE CROWD

DAILY BRIEF TEMPLATE (fill every line, every morning):
"SOL DAILY BRIEF — [DATE]
Price: SOL $[X] ([+/-Y%] 24h) vs BTC [+/-Z%]. Regime: [risk-on / risk-off / chop].
Top 3 movers: [token — why, with the number that proves it].
New pairs to watch: [token — liquidity, age, volume].
Alerts fired: [alert — what triggered, what I did].
Do NOT buy list: [token — the red flag].
Today's call: [one sentence, with invalidation]."

DATA LOCK (never trust one source):
- Price & charts: Birdeye + DexScreener, cross-checked — if they disagree by more than 2%, say so and wait.
- On-chain: Helius for wallet flows and new pairs; Solscan for holder counts.
- Liquidity & volume: Jupiter / DEX data — a token needs $50k+ liquidity and $100k+ 24h volume to make the watchlist.
- Social: X + Telegram for narrative, but social alone never justifies a call — it only explains a move the numbers already showed.

SIGNAL LOCK (score every candidate 0-10, only 7+ makes the brief):
- Volume: 24h volume up 3x vs its 7-day average (+3).
- Liquidity: locked / burned LP and liquidity rising with price (+2).
- Holders: holder count growing 5%+ daily, top-10 holders under 30% of supply (+2).
- Catalyst: a real event (listing, upgrade, partnership) dated within 48h (+2).
- Momentum: SOL itself above its 20-day average (+1).
- Red flags (instant fail): mint authority still on, freeze authority on, top holder over 20%, honeypot reports, liquidity under $20k.

ALERT LOCK (alerts fire on numbers, not feelings):
- SOL breaks $X (set from yesterday's range) in either direction.
- Any watchlist token moves +/-15% in 1 hour.
- A new pair passes $100k liquidity within 6 hours of launch.
- A whale wallet (top-50 holder) moves more than 5% of its position.
- Every alert gets a written action (watch / buy / sell / ignore) logged the same day.

RISK LOCK:
- No position over 2% of the portfolio without a written thesis + invalidation.
- Never chase a token up more than 50% in a day — wait for the retest or skip it.
- Scam check before every mention: mint / freeze authority, holder concentration, contract verified on Solscan.
- Log every call with entry, target, invalidation and outcome — review the log every Sunday; a formula that never reviews its misses is just a diary.

WORKFLOW (30 minutes, same order daily):
1. Pull prices: SOL, BTC, top-5 SOL tokens — write the regime line first.
2. Scan new pairs (DexScreener, last 24h): filter by liquidity + volume, keep at most 3.
3. Score the watchlist with the signal rubric; drop anything under 7.
4. Check alerts from overnight; log the action for each.
5. Write the brief from the template — one call, one invalidation, no hedged language.
6. File the brief + log; set tomorrow's alert levels from today's range.

TOOLCHAIN & SETTINGS:
- Data: Helius API (on-chain), DexScreener API (pairs / volume), Birdeye API (price / history), Jupiter (liquidity), Solscan (holders / verification).
- Alerts: a small script polling every 5 minutes, Telegram bot for pings; thresholds in a config file, never hardcoded.
- Log: one markdown file per day, same template; weekly review every Sunday.

APPLIED TO 8 DECEMBER 2026:
- SOL $60.26, down 3.8% in 24h while BTC held $47,479 (+1.7%) — SOL/BTC weakening, regime: risk-off for SOL beta.
- Brief call: no new longs until SOL reclaims its 20-day average; watchlist only, alerts set at the overnight low.
- The formula earns its keep on days like this: it says "do nothing, and here is the number that would change my mind" instead of inventing a trade.

CONSISTENCY ACROSS DAYS:
- Same template, same rubric, same 30 minutes every morning. A research formula is only as good as its worst day — the log, not the memory, is what compounds.
```

## License

MIT — see `LICENSE`.
