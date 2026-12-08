"""The true-up rule."""

RATE = 0.9412          # $ per kWh compensated


def credit(generation, share_pct, rate=RATE):
    """kWh and $ of a share (%) over the generation (kWh)."""
    kwh = round(generation * share_pct / 100, 2)
    return kwh, round(kwh * rate, 2)
