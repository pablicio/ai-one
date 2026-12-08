def capacity_factor(kwh, power_kw, hours=24):
    """Energy generated over the maximum possible, in %."""
    return round(kwh / (power_kw * hours) * 100, 1)


assert capacity_factor(7772, 2500) == 13.0
assert capacity_factor(1000, 100, hours=10) == 100.0
print(capacity_factor(7772, 2500))
