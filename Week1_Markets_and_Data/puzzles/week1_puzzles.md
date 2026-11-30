# Week 1 Puzzles — Probability & Expected Value

These are in the style of quant trading interviews (Jane Street, Optiver, IMC, SIG, Tower, Graviton, QRT…). Try each one **without** looking at the answer for at least 10 minutes. Then check it with a quick Python simulation, which is a great habit to build.

---

### 1. The dice game ⭐
You roll a fair die and receive the number shown in rupees. You may choose to re-roll once, but then you must keep the second roll. What is the optimal strategy, and what is the game worth?

<details><summary>Answer</summary>

A re-roll is worth 3.5 on average, so keep the first roll if it is 4, 5 or 6, and re-roll on 1, 2 or 3.
Value = (1/2)·(4+5+6)/3 + (1/2)·3.5 = 2.5 + 1.75 = **₹4.25**.
</details>

### 2. Make me a market ⭐
"Make me a market on the sum of two fair dice." Give a bid and ask. I then tell you I'll buy at your ask. What did you learn, and how should you update?

<details><summary>Answer</summary>

Fair value is 7, so quote around it, e.g. **6.5 bid / 7.5 ask**. A spread that is too tight risks adverse selection; too wide and nobody trades.
If they lift your offer (buy at your ask) on a fair game, either they're testing you or they know something (maybe the dice aren't fair). Raise your quotes, and ask what new information they might have. This is the core intuition of market making and adverse selection.
</details>

### 3. Ten coin flips ⭐⭐
You flip a fair coin 10 times. What is the probability of getting at least 8 heads?

<details><summary>Answer</summary>

(C(10,8) + C(10,9) + C(10,10)) / 2¹⁰ = (45 + 10 + 1) / 1024 = 56/1024 ≈ **5.47%**.
</details>

### 4. The bid-ask bounce ⭐⭐
The "true" price of a stock never changes, but trades happen randomly at the bid (99.99) or the ask (100.01) with equal probability. What is the lag-1 autocorrelation of trade-to-trade price changes?

<details><summary>Answer</summary>

Let trade prices be m + s·εₜ with εₜ = ±1 i.i.d. Then Δpₜ = s(εₜ − εₜ₋₁).
Var(Δp) = 2s², Cov(Δpₜ, Δpₜ₋₁) = −s². So the autocorrelation is **−0.5**.
This is Roll's (1984) model: negative autocorrelation in high-frequency returns can come purely from the bid-ask bounce, and you can even estimate the spread from it: spread = 2·√(−Cov). Remember this when your HFT "mean reversion" signal looks amazing in Week 3.
</details>

### 5. Kelly with a coin ⭐⭐
A coin lands heads with probability 0.6. You can bet any fraction of your wealth at even money, repeatedly. What fraction maximises long-run growth? What happens if you bet twice that?

<details><summary>Answer</summary>

Kelly: f* = p − q = 0.6 − 0.4 = **20%**.
Growth rate g(f) = 0.6·ln(1+f) + 0.4·ln(1−f). At f = 0.2, g ≈ 0.0201 per bet. At f = 0.4, g ≈ 0.6·ln 1.4 + 0.4·ln 0.6 ≈ 0.2019 − 0.2043 = **−0.0024**: you go broke in the long run even though every bet has positive expected value. Simulated in `notebooks/04`.
</details>

### 6. First to six ⭐⭐
A and B take turns rolling a die, starting with A. The first person to roll a 6 wins. What is P(A wins)?

<details><summary>Answer</summary>

P = 1/6 + (5/6)²·P → P = (1/6) / (1 − 25/36) = **6/11 ≈ 0.545**.
</details>

### 7. The prediction-market trader ⭐⭐
A contract pays ₹100 if India wins a match. It trades at 55 bid / 58 ask. You believe India wins with 62% probability. What is your expected profit per contract if you buy, and what if you sell? Your friend, whose forecasts are much better than yours, is quoting the market. Should you still buy?

<details><summary>Answer</summary>

Buy at 58: EV = 62 − 58 = **+₹4**. Sell at 55: EV = 55 − 62 = −₹7.
If the person on the other side forecasts better than you, their willingness to sell at 58 is information. Your 62% should move toward their price. This is adverse selection again: the question is not "is my number above the price?" but "why is someone willing to trade with me at this price?"
</details>

### 8. Expected maximum ⭐⭐⭐
You draw two independent Uniform(0,1) numbers. What is the expected value of the larger one? Of the smaller one? Generalise to n draws.

<details><summary>Answer</summary>

P(max ≤ x) = xⁿ → density n·xⁿ⁻¹ → E[max] = n/(n+1). For n = 2: **2/3**, and E[min] = **1/3**.
In general, E[k-th smallest of n] = k/(n+1).
</details>

### 9. Drawdown intuition ⭐⭐⭐
A strategy makes +10% or −10% each year with equal probability. After 2 years, what is the expected wealth, and what is the median? Why do they differ?

<details><summary>Answer</summary>

Outcomes: 1.21, 0.99, 0.99, 0.81 with probability ¼ each. Mean = **1.00**, median = **0.99**.
Volatility drags the typical (geometric) outcome below the average (arithmetic) one: geometric growth ≈ μ − σ²/2. This is why log returns and Kelly matter.
</details>

### 10. Spread estimate from data ⭐⭐⭐ (coding)
Using puzzle 4's result, write a function `roll_spread(trade_prices)` that estimates the bid-ask spread from a series of trade prices. Test it on simulated data with a known spread, then on real trades from Binance's `GET /api/v3/trades?symbol=BTCUSDT&limit=1000`. How close is it to the quoted spread?

---

**More practice:** Jane Street's monthly puzzles · *Heard on the Street* (Crack) · *A Practical Guide to Quantitative Finance Interviews* (Xinfeng Zhou) · *Fifty Challenging Problems in Probability* (Mosteller).
