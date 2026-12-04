"""Probabilistic and Deflated Sharpe Ratio.

References:
    Bailey, D. H. & López de Prado, M. (2012). The Sharpe Ratio Efficient Frontier.
    Bailey, D. H. & López de Prado, M. (2014). The Deflated Sharpe Ratio.
"""
import numpy as np
from scipy import stats

EULER_GAMMA = 0.5772156649015329


def sharpe_ratio(returns):
    """Per-period (non-annualised) Sharpe ratio."""
    r = np.asarray(returns, dtype=float)
    return r.mean() / r.std(ddof=1)


def probabilistic_sharpe_ratio(returns, sr_benchmark=0.0):
    """Probability that the true Sharpe exceeds `sr_benchmark` (per-period units),
    adjusting for sample length, skewness and kurtosis."""
    r = np.asarray(returns, dtype=float)
    n = len(r)
    sr = sharpe_ratio(r)
    skew = stats.skew(r)
    kurt = stats.kurtosis(r, fisher=False)  # raw kurtosis (normal = 3)
    denom = np.sqrt(1 - skew * sr + (kurt - 1) / 4 * sr ** 2)
    z = (sr - sr_benchmark) * np.sqrt(n - 1) / denom
    return float(stats.norm.cdf(z))


def expected_max_sharpe(trial_sharpes):
    """Expected maximum Sharpe ratio under the null of zero skill,
    given the dispersion of Sharpe ratios across all trials."""
    s = np.asarray(trial_sharpes, dtype=float)
    n_trials = len(s)
    if n_trials < 2:
        return 0.0
    sd = s.std(ddof=1)
    return float(sd * ((1 - EULER_GAMMA) * stats.norm.ppf(1 - 1 / n_trials)
                       + EULER_GAMMA * stats.norm.ppf(1 - 1 / (n_trials * np.e))))


def deflated_sharpe_ratio(returns, trial_sharpes):
    """PSR evaluated against the expected max Sharpe of all trials run.

    Returns the probability that the selected strategy's Sharpe is genuine
    after accounting for how many strategies were tried.
    """
    return probabilistic_sharpe_ratio(returns, expected_max_sharpe(trial_sharpes))
