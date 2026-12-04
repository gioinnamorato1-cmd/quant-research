"""Probability of Backtest Overfitting via Combinatorially Symmetric
Cross-Validation (CSCV).

Reference: Bailey, Borwein, López de Prado & Zhu (2017),
"The Probability of Backtest Overfitting".
"""
from itertools import combinations

import numpy as np


def _sharpe(block):
    sd = block.std(axis=0, ddof=1)
    sd[sd == 0] = np.nan
    return block.mean(axis=0) / sd


def probability_of_backtest_overfitting(returns_matrix, n_splits=16):
    """Estimate PBO.

    Args:
        returns_matrix: array (T periods x N strategy configurations).
        n_splits: even number of contiguous blocks to partition T into.

    Returns:
        (pbo, logits): share of splits where the in-sample winner ranks below
        the out-of-sample median, plus the logit distribution.
    """
    m = np.asarray(returns_matrix, dtype=float)
    if n_splits % 2:
        raise ValueError("n_splits must be even")
    blocks = np.array_split(m, n_splits, axis=0)
    logits = []
    for is_idx in combinations(range(n_splits), n_splits // 2):
        oos_idx = [i for i in range(n_splits) if i not in is_idx]
        is_sr = _sharpe(np.vstack([blocks[i] for i in is_idx]))
        oos_sr = _sharpe(np.vstack([blocks[i] for i in oos_idx]))
        best = np.nanargmax(is_sr)
        rank = (np.sum(oos_sr < oos_sr[best]) + 1) / (len(oos_sr) + 1)
        logits.append(np.log(rank / (1 - rank)))
    logits = np.array(logits)
    return float(np.mean(logits <= 0)), logits
