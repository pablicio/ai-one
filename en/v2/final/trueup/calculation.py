"""The true-up rule."""

RATE = 0.9412          # $ per kWh compensated


def credit(generation, share_pct, rate=RATE):
    """kWh and $ of a share (%) over the generation (kWh)."""
    kwh = round(generation * share_pct / 100, 2)
    return kwh, round(kwh * rate, 2)


def leftover(generation, credits, rate=RATE):
    """$ that rounding leaves at a plant; by the
    rules, it goes to headquarters."""
    return round(generation * rate - sum(credits), 2)
