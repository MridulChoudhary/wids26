# Week 1 — Markets & Data

**Goal:** understand how an electronic market actually works, get comfortable pulling and cleaning market data in Python, and run your first (honest) backtest.

**Time:** ~8–10 hours.

## What's in this folder

| Path | What it is | Time |
|---|---|---|
| [`notes/01_market_microstructure.md`](notes/01_market_microstructure.md) | Core concepts: exchanges, order types, the limit order book, spread, mid, microprice, maker/taker, slippage | 1.5 h |
| [`notes/02_returns_and_risk.md`](notes/02_returns_and_risk.md) | Simple vs log returns, volatility and annualisation, Sharpe, drawdown, stylised facts | 1 h |
| [`notebooks/01_data_and_returns.ipynb`](notebooks/01_data_and_returns.ipynb) | Download prices, compute returns and volatility, check stylised facts | 1.5 h |
| [`notebooks/02_order_book_basics.ipynb`](notebooks/02_order_book_basics.ipynb) | Pull a live crypto order book, compute spread, imbalance and microprice, plot depth | 1.5 h |
| [`notebooks/03_first_backtest.ipynb`](notebooks/03_first_backtest.ipynb) | Vectorised moving-average backtest with transaction costs and performance metrics | 1.5 h |
| [`notebooks/04_prediction_markets_intro.ipynb`](notebooks/04_prediction_markets_intro.ipynb) | Prices as probabilities; pull live Polymarket / Kalshi / Manifold markets | 1 h |
| [`assignment/ASSIGNMENT.md`](assignment/ASSIGNMENT.md) | **Graded deliverable for Week 1** | 2–3 h |
| [`puzzles/week1_puzzles.md`](puzzles/week1_puzzles.md) | Quant-interview style probability puzzles (optional, but strongly recommended) | — |
| [`RESOURCES.md`](RESOURCES.md) | Curated free reading and videos | — |

## Suggested order

1. Read `notes/01` → run `notebooks/02` (order book).
2. Read `notes/02` → run `notebooks/01` (returns).
3. Run `notebooks/03` (backtest), then `notebooks/04` (prediction markets).
4. Do the assignment.
5. Puzzles whenever you have 20 spare minutes.

## By the end of the week you should be able to

- Explain what a limit order book is, and the difference between a market order and a limit order.
- Compute spread, mid-price, order-book imbalance and microprice from a book snapshot.
- Compute and annualise returns and volatility, and explain why we usually use log returns.
- Run a vectorised backtest **without look-ahead bias**, include transaction costs, and report Sharpe ratio and max drawdown.
- Read a prediction-market price as an implied probability.

## Deliverable

See [`assignment/ASSIGNMENT.md`](assignment/ASSIGNMENT.md). Submit in your fork under `submissions/<roll-no>/week1/`.
