# Notes 02 — Returns, Volatility & Performance Metrics

## 1. Returns

**Simple return:** `R_t = P_t / P_{t-1} − 1`
**Log return:** `r_t = ln(P_t / P_{t-1}) = ln(1 + R_t)`

Why quants usually prefer log returns:
- They **add up over time**: the return from day 0 to day T is `Σ r_t`.
- They're roughly symmetric and closer to normally distributed.
- For small moves `r ≈ R` (a 1% move: R = 0.0100, r = 0.00995).

But **simple returns add across assets** (portfolio return = weighted sum of simple returns), so use simple returns when combining positions.

## 2. Volatility

Volatility = standard deviation of returns. It scales with the **square root of time** (if returns are independent):

`σ_annual = σ_daily × √252` (stocks, ~252 trading days)
`σ_annual = σ_daily × √365` (crypto, trades every day)
`σ_annual = σ_1min × √(minutes per year)`

Volatility is **not constant**: calm periods and turbulent periods cluster together (*volatility clustering*). A rolling 20-day volatility shows this clearly (see `notebooks/01`).

## 3. Stylised facts of financial returns

Patterns seen in almost every asset, every decade:

1. **Fat tails** — extreme moves are far more common than a normal distribution predicts (excess kurtosis > 0).
2. **Volatility clustering** — big moves follow big moves. Returns have ~zero autocorrelation, but |returns| and returns² are clearly autocorrelated.
3. **Near-zero autocorrelation of returns** at daily scale — prices are hard to predict from their own past.
4. **Leverage effect** — for equities, volatility tends to rise when prices fall.
5. **Aggregational Gaussianity** — returns over longer horizons look more normal.

## 4. Performance metrics

| Metric | Formula | Notes |
|---|---|---|
| **Annualised return** | `mean(r) × N` | N = periods per year |
| **Annualised vol** | `std(r) × √N` | |
| **Sharpe ratio** | `(mean(r) − r_f) / std(r) × √N` | Most-used metric; > 1 is good, > 2 is very good *after costs* |
| **Sortino ratio** | Like Sharpe but divides by downside deviation only | Doesn't punish upside volatility |
| **Max drawdown** | `min_t (equity_t / max_{s≤t} equity_s − 1)` | Worst peak-to-trough loss |
| **Calmar ratio** | annual return / |max drawdown| | |
| **Hit rate** | % of trades that make money | Meaningless without average win/loss size |
| **Turnover** | average |change in position| per period | Drives transaction costs |

## 5. The three sins of backtesting (preview of Week 2)

1. **Look-ahead bias** — using information you wouldn't have had at the time (e.g. trading on today's close using a signal computed *from* today's close). Fix: shift signals by one period.
2. **Ignoring costs** — spread, fees, slippage. Fix: subtract cost × turnover.
3. **Overfitting** — trying 500 parameter combos and reporting the best. Fix: hold-out data, walk-forward testing, fewer knobs.

## Check yourself

1. A stock goes 100 → 110 → 99. Compute simple and log returns for each step and in total. Which ones add up?
2. Daily vol is 1.2%. What is the annualised vol for a stock? For a crypto asset?
3. Why is a Sharpe ratio of 3 on a backtest with 1 year of data and 200 parameter combinations tried not impressive?

<details><summary>Answers</summary>

1. Simple: +10%, −10%; total −1% (the simple returns don't add: +10% − 10% ≠ −1%). Log: +0.0953, −0.1054; total −0.0101 = ln(0.99) ✓ (log returns add).
2. 1.2% × √252 ≈ 19.0%; 1.2% × √365 ≈ 22.9%.
3. With many tries, the best one is likely lucky (multiple testing). One year is also a small sample, so the standard error of the Sharpe is roughly 1.
</details>
