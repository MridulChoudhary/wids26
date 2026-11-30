# Notes 01 — Market Microstructure 101

> *Market microstructure* is the study of how trading actually happens: who sends which orders, how they get matched, and how prices form as a result. Every HFT and market-making strategy lives here.

---

## 1. Who is in the market?

| Participant | What they want | Typical behaviour |
|---|---|---|
| **Investors / funds** | Build a position over days to years | Large orders, sliced into small pieces to hide them |
| **Market makers** | Earn the bid-ask spread, stay flat on inventory | Post buy *and* sell limit orders continuously |
| **Directional / HFT traders** | Predict short-term moves | Take liquidity when they think price will move |
| **Arbitrageurs** | Lock in price differences between related instruments | Trade two or more venues/products at once |
| **Retail / noise traders** | Varied | Mostly market orders, small size |

A market maker's biggest enemy is **adverse selection**: trading against someone who knows more than you (e.g. you sell to a trader who just saw news that the price is about to jump).

---

## 2. Order types

- **Market order** — "Buy 10 now at whatever price." Guaranteed execution, *not* guaranteed price. It **takes** liquidity.
- **Limit order** — "Buy 10 at ₹100 or better." Guaranteed price, *not* guaranteed execution. If it doesn't fill immediately it **rests** in the book and **provides** liquidity.
- **Cancel / modify** — Most orders sent by HFTs are cancelled before they ever trade (cancel-to-trade ratios of 10:1 to 100:1 are common).
- Others: IOC (immediate-or-cancel), FOK (fill-or-kill), post-only (rejected if it would take liquidity), stop orders.

---

## 3. The Limit Order Book (LOB)

The LOB is the list of all resting limit orders, grouped by price.

```
         ASKS (sellers)
  price    size
  100.04   300
  100.03   150
  100.02    80   <- best ask  (a)
  ------------------------------  spread = a - b = 0.03
  99.99    120   <- best bid  (b)
  99.98    500
  99.97    260
         BIDS (buyers)
```

Key quantities (we compute all of these in `notebooks/02`):

| Quantity | Formula | Meaning |
|---|---|---|
| Best bid `b`, best ask `a` | top of each side | Best prices you can sell/buy at right now |
| **Spread** | `a − b` | Cost of a round trip; what market makers try to earn |
| **Mid-price** | `(a + b) / 2` | Naive "fair price" |
| Relative spread (bps) | `(a − b) / mid × 10⁴` | Spread comparable across assets |
| **Order-book imbalance** | `I = (Vb − Va) / (Vb + Va)` | Between −1 and +1; positive = more buying interest |
| **Microprice** | `(a·Vb + b·Va) / (Vb + Va)` | Size-weighted mid that leans toward the side likely to be hit next |
| Depth | cumulative size up to some distance from mid | How much you can trade before moving the price far |

(`Vb`, `Va` = size at best bid / best ask.)

**Intuition for microprice:** if the bid has 1,000 shares and the ask only 10, the ask is about to be eaten and the next mid will probably be higher. The microprice sits close to the ask to reflect that. Imbalance is one of the most robust short-horizon predictors in HFT — we exploit it in Week 3.

### Price-time priority
Most exchanges match orders by **price first, then time**: at the same price, the order that arrived first fills first. This is why HFT firms care about **queue position** and **latency** (microseconds matter).

### Tick size
Prices move in discrete steps (ticks). If the spread is usually exactly one tick, the asset is **large-tick** (e.g. many liquid stocks); queue position matters a lot. If the spread is many ticks, it's **small-tick** (e.g. BTC on many venues).

---

## 4. Makers, takers and fees

- **Maker** = your resting limit order got hit. Many venues give a fee *rebate* or lower fee.
- **Taker** = you crossed the spread. You pay a higher fee.
- A taker buying with a market order pays roughly **half the spread + taker fee** versus the mid. That is the minimum edge any "taking" strategy must beat.

---

## 5. Slippage and market impact

- **Slippage**: your fill price is worse than the price you saw when deciding (the book moved, or your order walked through several levels).
- **Market impact**: your own trading moves the price. A common rule of thumb is the *square-root law*: impact ∝ σ · √(Q / V), where Q is your size and V the daily volume.
- **Lesson for backtests:** a strategy that ignores costs and impact is fiction. In `notebooks/03` you will see a profitable-looking strategy die once costs are included.

---

## 6. How prediction markets fit in

A prediction-market contract (Kalshi, Polymarket) pays **₹/$1 if an event happens, 0 otherwise**. Its price between 0 and 1 is therefore the market's **implied probability**. It still trades on a limit order book, so everything above (spread, imbalance, market making, adverse selection) applies. The difference is that the "fundamental value" is a probability, and it converges to exactly 0 or 1 at resolution. We go deep in Week 4.

---

## Check yourself

1. The best bid is 250.10 (size 40) and the best ask is 250.30 (size 10). Compute spread, mid, imbalance and microprice. Which way would you guess the next mid move goes?
2. Why does a market maker hate adverse selection? Give a concrete example.
3. You send a market buy for 200 units into the book drawn in Section 3. What is your average fill price? How much slippage versus the mid?

<details><summary>Answers</summary>

1. Spread 0.20; mid 250.20; I = (40−10)/50 = 0.6; microprice = (250.30·40 + 250.10·10)/50 = 250.26. Up — buying interest dominates.
2. They sell just before the price rises (or buy just before it falls), so they lose more than the spread they earn. E.g. quoting a stock right before an earnings surprise.
3. 80 @ 100.02 + 120 @ 100.03 = 20,005.2 → avg 100.026. Mid is 100.005, so slippage ≈ 0.021 per unit (≈ 2.1 bps).
</details>
