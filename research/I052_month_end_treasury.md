# I052 — Month-End Treasury Rebalancing (rates)

**Type:** Rates / fixed income · now part of the I157 book
**Status:** Inconclusive, edge weakening · parked pending futures replication

> Signal construction and parameters are intentionally not disclosed.

## Hypothesis

Bond index funds and other benchmarked investors rebalance around month-end,
when index duration extends. These flows are driven by rules rather than views,
so they can create predictable price pressure in Treasuries.

## Evidence

**QuantConnect training test (IEF/TLT, Mar 2015 – Dec 2019): passed**

| Metric | Result |
|---|---|
| Month-end windows | 58 |
| Mean return per window, after costs | +10.8 bp |
| Profit factor | 1.91 |
| Newey–West (HAC) t-stat | 2.06 |
| 2× cost stress test | Passed (+4.9 bp per window) |

**Independent long-history replication (free daily data, TLT 2010–2026, before costs)**

| | Month-end windows | Other windows |
|---|---|---|
| Mean return | **+36.5 bp** | +0.7 bp |
| Hit rate | **62%** | 51% |

- t = 3.55 (TLT); t = 4.68 using IEF
- Positive in 16 of 17 years

**Mechanism check**

- Effect present 1980–2001, **absent 1962–1979**, before bond index funds existed.
  This supports index-fund rebalancing as the cause, not a data artefact.

**Portfolio context**

- Inside a multi-strategy stress test (2010–26, capped leverage, after costs), the
  bond leg had a Sharpe of 0.81. This is descriptive only: it was selected from
  ~150 ideas, so it is not used as evidence of skill.

## Why it is parked

- The 2026 out-of-sample check on QuantConnect **failed**: 2026 was −5.1% through October.
- Deflated Sharpe and PBO have not yet been computed for this strategy.

## Verdict

Historically real and robust to 2× costs, but weakening, with a losing 2026.
Rather than re-tuning it to fit recent data, it is parked. A futures-based
QuantConnect replication (I157) is pre-registered and has not yet been run.
