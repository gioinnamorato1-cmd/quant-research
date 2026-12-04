import numpy as np

from validation.deflated_sharpe import (deflated_sharpe_ratio, expected_max_sharpe,
                                        probabilistic_sharpe_ratio)
from validation.multiple_testing import benjamini_hochberg, bonferroni
from validation.newey_west import newey_west_tstat
from validation.pbo import probability_of_backtest_overfitting
from validation.preregister import register, verify

rng = np.random.default_rng(0)


def test_psr_detects_real_edge():
    strong = rng.normal(0.002, 0.01, 2500)
    noise = rng.normal(0.0, 0.01, 2500)
    assert probabilistic_sharpe_ratio(strong) > 0.99
    assert probabilistic_sharpe_ratio(noise) < 0.99


def test_dsr_penalises_many_trials():
    r = rng.normal(0.0005, 0.01, 2500)
    few = rng.normal(0, 0.01, 5)
    many = rng.normal(0, 0.02, 500)
    assert expected_max_sharpe(many) > expected_max_sharpe(few)
    assert deflated_sharpe_ratio(r, many) < deflated_sharpe_ratio(r, few)


def test_pbo_near_half_for_pure_noise():
    # With no real edge, the in-sample winner is a coin flip out of sample.
    pbos = [probability_of_backtest_overfitting(
        np.random.default_rng(s).normal(0, 0.01, (1000, 50)), n_splits=10)[0]
        for s in range(10)]
    assert 0.35 < np.mean(pbos) < 0.65


def test_pbo_low_for_genuine_winner():
    m = rng.normal(0, 0.01, (1000, 50))
    m[:, 0] += 0.003
    pbo, _ = probability_of_backtest_overfitting(m, n_splits=10)
    assert pbo < 0.1


def test_multiple_testing():
    p = np.array([0.001, 0.008, 0.039, 0.041, 0.6])
    assert bonferroni(p).tolist() == [True, True, False, False, False]
    assert benjamini_hochberg(p).sum() >= bonferroni(p).sum()


def test_newey_west():
    t, p = newey_west_tstat(rng.normal(0.01, 0.01, 500))
    assert t > 5 and p < 0.001


def test_preregistration(tmp_path):
    spec, reg = tmp_path / "H1.md", tmp_path / "registry.csv"
    spec.write_text("Hypothesis: month-end flows predict returns.")
    register(spec, reg)
    assert verify(spec, reg)
    spec.write_text("Hypothesis: edited after the fact.")
    assert not verify(spec, reg)
