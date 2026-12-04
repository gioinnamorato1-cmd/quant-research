"""Multiple-testing corrections for families of strategy tests."""
import numpy as np


def bonferroni(p_values, alpha=0.05):
    """Reject H0 where p < alpha / m (controls family-wise error rate)."""
    p = np.asarray(p_values, dtype=float)
    return p < alpha / len(p)


def benjamini_hochberg(p_values, alpha=0.05):
    """Benjamini–Hochberg step-up procedure (controls false discovery rate)."""
    p = np.asarray(p_values, dtype=float)
    m = len(p)
    order = np.argsort(p)
    thresholds = alpha * np.arange(1, m + 1) / m
    passed = p[order] <= thresholds
    reject = np.zeros(m, dtype=bool)
    if passed.any():
        k = np.max(np.where(passed)[0])
        reject[order[: k + 1]] = True
    return reject
