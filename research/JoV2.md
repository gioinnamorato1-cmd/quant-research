# JoV2 — Market-Exposure Model

**Type:** Equity market-exposure (timing) model
**Goal:** A better way to own the market: capture most of the equity premium while
cutting drawdowns.
**Status:** Paper trading since November 2026

> Signal construction and parameters are intentionally not disclosed.

## Backtest (2002–2026)

| Metric | JoV2 | SPY (buy & hold) |
|---|---|---|
| Annual return | **12.4%** | 10.0% |
| Sharpe ratio | **0.81** | 0.51 |
| Maximum drawdown | **27%** | 55% |

## Validation

- Pre-registered before testing
- Passed 2× transaction-cost stress test
- Evaluated with Deflated Sharpe Ratio, overfitting-probability and
  multiple-testing checks (see `../validation/`)
- Now in live forward testing to confirm backtest behaviour
