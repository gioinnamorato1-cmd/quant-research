# Quantitative Research — Process & Validation Toolkit

Independent systematic trading research (2026–present), run with two partners.
This repository documents **how** we research and validate strategies. Strategy
rules, signals and parameters are deliberately kept private.

## Why this exists

Most backtests that look good are overfit. Our process is built around one
question: *how do we stop fooling ourselves?* Every idea is pre-registered,
tested once on data it has never seen, and corrected for the number of things we
tried before it.

## Process at a glance

1. **Hypothesis first.** Each idea is written down (mechanism, universe, holding
   period, success criteria) *before* any code is run.
2. **Pre-registration.** The spec is fingerprinted with SHA-256 and timestamped
   (`validation/preregister.py`), so the test cannot be quietly changed afterwards.
3. **Automated implementation.** An AI-agent pipeline implements and debugs each
   strategy in QuantConnect from the written spec.
4. **In-sample evaluation** with realistic costs, then **2× cost stress tests**.
5. **Statistical hurdles** (see `validation/`):
   - Deflated Sharpe Ratio — adjusts for the number of trials and non-normal returns
   - Probability of Backtest Overfitting via CSCV
   - Multiple-testing control (Bonferroni, Benjamini–Hochberg FDR)
   - Newey–West t-statistics for autocorrelated returns
   - Parameter plateau checks (performance must not hinge on one exact setting)
6. **Sealed holdout.** A final out-of-sample period is opened once, only for
   strategies that clear every hurdle above.
7. **Forward test.** Survivors are paper-traded and their forecasts logged before
   outcomes are known.

300+ pre-registered tests have been run so far; the large majority were rejected.

## Current results

| Strategy | Type | Key results | Status |
|---|---|---|---|
| **JoV2** | Market-exposure model (equities) | Backtest 2002–2026: **12.4%** annual return vs **10.0%** SPY, Sharpe **0.81** vs **0.51**, max drawdown **27%** vs **55%** | Paper trading since Nov 2026 |
| **T0E** | SPX 0DTE short strangles (options) | 2016–2026 with real option quotes: Sharpe **0.80**, max drawdown **4.6%**, 1,655 trades. Sealed hold-out (2025–26): Sharpe **1.21** vs **0.07** for the plain version. PBO **8.2%**. Correlation to JoV2: **0.06** | Hold-out passed; paper-trading build in progress |
| **I052** | Month-end Treasury rebalancing (rates) | Month-end windows **+36.5 bp** vs +0.7 bp otherwise (TLT 2010–26, t = 3.55); passed 2× costs; effect absent before bond index funds existed | Parked: 2026 out-of-sample failed, edge weakening |

I052 is included deliberately: a strategy with strong historical evidence that
was **parked rather than re-tuned** when out-of-sample results turned negative.
That decision is the process working as designed.

See [`research/`](research/) for full write-ups.

## Repository layout

```
validation/
  deflated_sharpe.py    Probabilistic & Deflated Sharpe Ratio (Bailey & López de Prado)
  pbo.py                Probability of Backtest Overfitting via CSCV
  multiple_testing.py   Bonferroni and Benjamini–Hochberg corrections
  newey_west.py         HAC (Newey–West) t-statistic for mean returns
  preregister.py        SHA-256 fingerprinting of hypothesis specs
research/
  METHODOLOGY.md        Full research protocol
  JoV2.md               Equity market-exposure model
  T0E_spx_short_strangles.md       SPX 0DTE options strategy
  I052_month_end_treasury.md       Month-end Treasury rebalancing (rates)
tests/                  Unit tests for the toolkit
```

## Quick start

```bash
pip install -r requirements.txt
python -m pytest tests/
```

## Author

Giovanni Innamorato — BBA, IE University (2028)
