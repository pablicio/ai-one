from trueup.calculation import credit


def test_zero_share_receives_nothing():
    assert credit(126809.824, 0) == (0.0, 0.0)
