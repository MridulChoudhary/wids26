# HFT signals

## Order-flow imbalance (Cont, Kukanov & Stoikov 2014)
From one top-of-book update to the next:
`e = 1[Pb ≥ Pb_prev]·qb − 1[Pb ≤ Pb_prev]·qb_prev − 1[Pa ≤ Pa_prev]·qa + 1[Pa ≥ Pa_prev]·qa_prev`
OFI is the sum of `e` over an interval. It explains the *same-interval* price change far better than it predicts the next one; do not confuse the two.

## Microprice
The size-weighted mid from Week 1 is a first approximation. Stoikov (2018) defines the micro-price as the expected future mid given imbalance and spread, estimated from data.

## Matching and queues
Price-time priority: best price first, then first in. Your fill depends on the volume queued ahead of you.

## Latency and costs
A prediction is only useful if it survives the delay before your order arrives and beats half the spread plus fees.

## Validation
Labels overlap in time, so random shuffling leaks. Split by time and drop (purge) the rows whose label window crosses the split.
