# Alpha & Backtesting

**Alpha** is return that is not explained by simply holding the market. Test it by regressing strategy returns on benchmark returns: `r = α + β·r_m + ε`.

## Signal families
- **Momentum:** recent winners keep winning. Signal: sign of the past 3–12 month return.
- **Mean reversion:** stretched prices snap back. Signal: minus the rolling z-score.
- **Pairs / stat-arb:** two related prices whose spread `y − βx` is stationary.

## Cointegration (Engle–Granger)
Correlation is about returns moving together; cointegration is about a price combination that does not drift away.
1. Regress `log y` on `log x` to get β. 2. Test the residual for a unit root (`statsmodels.tsa.stattools.coint` does both).
Half-life of the spread: fit `Δs_t = a + b·s_{t−1}`; half-life = `−ln 2 / ln(1 + b)`.

## Ways a backtest lies
Look-ahead (including fitting β or z-score statistics on the full sample), survivorship bias, ignored costs and borrow constraints, and trying many variants and reporting the best.

## Walk-forward
Fit on a window, trade the next block, roll forward. Only the stitched out-of-sample blocks count.

> In India, shorting cash equities overnight is restricted; a real pairs trade would use futures or SLB.
