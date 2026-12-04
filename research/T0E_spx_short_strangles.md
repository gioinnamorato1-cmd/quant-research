# T0E — SPX Same-Day Short Strangles (QOP1 family)

**Type:** Options / volatility selling
**Status:** Backtest passed its sealed hold-out · paper-trading build in progress

> Model details, filters and parameters are intentionally not disclosed.

## What it does

Sells a strangle on same-day-expiry (0DTE) SPX options. A proprietary
volatility model selects strikes and position size; a daily filter decides
whether to trade at all; every position has a hard stop at 2× the premium collected.

## Full history (QuantConnect, real option quotes, Jan 2016 – Nov 2026)

| Metric | Result |
|---|---|
| Trades | 1,655 |
| Win rate | 72% |
| Net Sharpe | **0.80** (t = 2.64) |
| Max drawdown | **4.6%** |
| Positive years | 8 of 11 |
| CAGR | 1.4%, at a deliberately small test size on $1M (see note) |

## Sealed hold-out (Jan 2025 – Nov 2026, untouched until final test)

| Version | Sharpe | Max drawdown / worst days |
|---|---|---|
| **T0E (with model)** | **1.21** | 4.7% max drawdown |
| Plain strangle, no model | 0.07 | ~−$54k worst days |

The comparison suggests the strike, sizing and stop rules, not just the act of
selling premium, are what drive the result. The hold-out test had limited
statistical power (48%), so this is **supporting evidence, not proof**.

## Robustness

- **Probability of Backtest Overfitting (CSCV): 8.2%** for this strategy family
- **Diversification:** daily correlation with JoV2 is 0.06, close to
  uncorrelated; combining the two raises portfolio Sharpe with almost no extra drawdown

## Note on CAGR

Position size was kept intentionally small during testing to isolate the edge
from leverage. Sharpe ratio, drawdown and the comparison with the plain version
are the meaningful metrics; CAGR scales with the size chosen.

## Next step

A paper-trading build is in progress on QuantConnect. It is not yet paper or
live trading.
