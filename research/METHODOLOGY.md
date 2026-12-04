# Research Protocol

## 1. Principles

- **No hypothesis, no test.** Every test starts from an economic mechanism
  (who is trading, why, and why the effect should persist), not from data mining.
- **Count everything.** Every variant tried is logged, including failures. The
  number of trials feeds directly into the Deflated Sharpe Ratio and
  multiple-testing corrections.
- **Assume it's overfit until proven otherwise.** A strategy must clear every
  hurdle below; passing most of them is a rejection.

## 2. Pre-registration

Before any code runs, a spec is written containing:

- Mechanism and hypothesis
- Universe, data source and sample period
- Signal definition at a high level, holding period and rebalancing rule
- Cost assumptions
- Pass/fail criteria (minimum Sharpe, maximum drawdown, statistical thresholds)

The spec is hashed with SHA-256 and timestamped (`validation/preregister.py`).
Any change after that point creates a new, separately counted hypothesis.

## 3. Implementation

An AI-agent pipeline implements each spec in QuantConnect, runs the backtest and
debugs errors autonomously. Specs, not ad-hoc tweaks, drive the code, so the
pipeline cannot "accidentally" optimise toward a better-looking result.

## 4. Validation hurdles

| Hurdle | Purpose |
|---|---|
| Realistic costs + **2× cost stress test** | Edge must survive pessimistic execution |
| **Newey–West t-statistic** | Significance under autocorrelated returns |
| **Deflated Sharpe Ratio** | Adjusts for number of trials, skew and fat tails |
| **Probability of Backtest Overfitting (CSCV)** | How often the in-sample winner fails out of sample |
| **Bonferroni / Benjamini–Hochberg** | Controls false discoveries across the test family |
| **Parameter plateau check** | Performance must hold across neighbouring parameters |
| **Diebold–Mariano test** | Forecast-based signals must beat a naive benchmark |
| **Monte Carlo false-positive / power checks** | Confirms the pipeline would reject noise and detect real effects |

## 5. Sealed holdout

The most recent data segment is never touched during development. It is opened
once, only for strategies that pass Section 4. One look; no re-tuning afterwards.

## 6. Forward testing

Survivors move to paper trading, with forecasts logged before outcomes are
known. Results are compared with backtest expectations before any capital is
committed.

## 7. Outcome to date

300+ pre-registered tests; the large majority rejected.

- **JoV2** (equities): paper trading
- **T0E** (SPX options): passed sealed hold-out; paper-trading build in progress
- **I052** (rates): historically significant but failed its 2026 check; parked
  rather than re-tuned, with a futures replication pre-registered
