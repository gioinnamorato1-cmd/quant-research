"""Newey–West (HAC) t-statistic for the mean of an autocorrelated series."""
import numpy as np
from scipy import stats


def newey_west_tstat(returns, lags=None):
    """t-statistic and two-sided p-value for mean(returns) != 0,
    using Bartlett-kernel HAC standard errors."""
    r = np.asarray(returns, dtype=float)
    n = len(r)
    if lags is None:
        lags = int(np.floor(4 * (n / 100) ** (2 / 9)))
    e = r - r.mean()
    lrv = e @ e / n
    for k in range(1, lags + 1):
        w = 1 - k / (lags + 1)
        lrv += 2 * w * (e[k:] @ e[:-k]) / n
    se = np.sqrt(lrv / n)
    t = r.mean() / se
    p = 2 * (1 - stats.t.cdf(abs(t), df=n - 1))
    return float(t), float(p)
