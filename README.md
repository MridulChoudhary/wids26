# Order Books to Prediction Markets
### Quant Trading, HFT & Market Making in Python — WiDS 6.0 (Analytics Club, IIT Bombay)

A 5-week guided project that takes you from "what is a limit order book?" to building and evaluating your own trading strategy, including market making and prediction-market trading.

| Week | Theme | You will build |
|---|---|---|
| **1** | [Markets & Data](./Week1_Markets_and_Data) | Data pipeline, return/volatility analysis, order-book snapshot tool, first backtest |
| 2 | [Alpha & Backtesting Done Right](./Week2_Alpha_and_Backtesting) | Momentum / mean-reversion / pairs strategies with an honest out-of-sample report |
| 3 | [HFT & Market Microstructure](./Week3_HFT_Microstructure) | Event-driven LOB simulator + short-horizon price-move classifier |
| 4 | Market Making & Prediction Markets | Avellaneda–Stoikov market maker + calibration study on resolved markets |
| 5 | **Capstone: Build a Trading Desk** | End-to-end strategy, scored on a hidden out-of-sample leaderboard |

Week 4 and 5 folders will be released at the start of each week.

## Setup (do this before Week 1)

```bash
git clone https://github.com/MridulChoudhary/wids26.git
cd wids26
python -m venv .venv
# Windows: .venv\Scripts\activate     macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
jupyter lab
```

Prefer not to install anything? Open any notebook in **Google Colab** (File → Open notebook → GitHub → paste the repo URL). Each notebook installs what it needs in its first cell.

Every notebook that downloads live data **falls back to synthetic data** if the network or an API fails, so you can always run it end to end.

## How the project works

- **Each week:** read the notes → run the notebooks → do the assignment → try the puzzles.
- **Submissions:** fork this repo, put your work in `submissions/<your-roll-no>/weekN/`, and share the link of your fork in the form/group by the deadline.
- **Weekly time:** 8–10 hours.
- **Doubts:** ask in the group. Before asking, read the error message and say what you've tried.

## Ground rules

- **No real money.** Everything in this project is backtests, simulators, or paper/play-money trading.
- Nothing here is investment advice.
- Use AI tools to learn, not to skip learning: you must be able to explain every line you submit.
