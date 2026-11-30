# Week 1 Assignment — Market Data Toolkit & First Strategy Report

**Due:** end of Week 1 (exact date announced in the group)
**Submit:** in your fork, under `submissions/<roll-no>/week1/`, containing
- `toolkit.py` (your completed version of [`starter/toolkit.py`](starter/toolkit.py))
- `week1_report.ipynb` (analysis + plots + short written answers)

**Total: 100 points.** Code must run top to bottom with `Kernel → Restart & Run All`.

---

## Part A — Toolkit (30 pts)

Complete every function marked `TODO` in `starter/toolkit.py`. Run the built-in checks with:

```bash
python toolkit.py
```

All checks must print `PASS`. You'll reuse this file every week, so keep it clean.

| Function | Points |
|---|---|
| `log_returns`, `annualised_vol` | 5 |
| `sharpe`, `sortino`, `max_drawdown` | 10 |
| `book_features` (spread, mid, imbalance, microprice) | 8 |
| `market_order_avg_price` | 7 |

## Part B — Stylised facts across assets (25 pts)

Pick **4 assets** from different classes: at least one Indian stock/index (`.NS`), one US stock, one crypto (`-USD`), and one of your choice (gold `GC=F`, USD/INR `INR=X`, …). Use ≥ 3 years of daily data.

1. A table with annualised return, annualised vol, skew, excess kurtosis, and the lag-1 autocorrelation of returns and of |returns|, for each asset. (10)
2. One figure with rolling 63-day annualised volatility for all four assets. (5)
3. In 5–8 sentences: which stylised facts hold for every asset? Which asset is the odd one out, and why might that be? (10)

## Part C — Order book snapshot study (20 pts)

Using the Binance public API (or the synthetic book in `notebooks/02` if it's blocked for you; say which one you used):

1. For `BTCUSDT`, `ETHUSDT` and one less liquid pair, report spread (bps), top-5 imbalance and microprice − mid. (6)
2. Plot slippage (bps vs mid) for market buys of $1k, $10k, $100k, $1M notional for all three pairs on one chart. (8)
3. Collect at least 10 minutes of 1-second snapshots for one pair. Report the correlation between top-5 imbalance and the next-second mid change, and show the bucketed bar chart. Does it look tradable after paying the spread? Explain in 3–4 sentences. (6)

## Part D — A strategy report (25 pts)

Design **one** simple rule-based strategy on daily data (moving-average crossover, breakout, RSI mean reversion, momentum, or your own idea).

1. Backtest it on one asset **without look-ahead bias** (signals shifted correctly) and with costs of **10 bps per unit of turnover**. (8)
2. Report Sharpe, Sortino, max drawdown, annual turnover, and compare with buy & hold. Include the equity curve and drawdown plots. (7)
3. Split the data 70/30. Choose parameters on the first 70% only, then report performance on the last 30%. How much did performance drop? (6)
4. In ≤ 150 words: would you trade this with real money? Why or why not? (4)

---

## Bonus (+10, capped at 100)

- Prediction markets: find a question listed on both Kalshi and Polymarket (or two closely related contracts), and compare the implied probabilities, spreads and fees. Is there an arbitrage after all costs? (+5)
- Solve any 3 puzzles from `puzzles/week1_puzzles.md`, with a short simulation in Python that confirms each answer. (+5)

## Grading notes

- A beautiful Sharpe ratio is **not** what gets marks. Honest methodology does: correct shifting, costs, a clean out-of-sample test, and clear reasoning.
- Plots need titles, axis labels and units.
- Copying another mentee's code gives both of you 0 for that part.
