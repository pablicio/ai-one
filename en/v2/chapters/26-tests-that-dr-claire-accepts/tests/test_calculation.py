import numpy as np

from trueup.calculation import credit, leftover


def test_mr_dirceu_credit():
    assert credit(126809.824, 1.3954) == (1769.5, 1665.45)


def test_leftover_is_only_rounding():
    # holds for any generation: at most one cent
    # per member
    shares = [33.3333, 33.3333, 33.3334]
    rng = np.random.default_rng(2027)
    for generation in rng.uniform(10_000, 300_000, size=1000):
        dollars = [credit(generation, c)[1] for c in shares]
        assert abs(leftover(generation, dollars)) <= 0.01 * len(shares)
