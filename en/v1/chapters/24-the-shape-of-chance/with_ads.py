from distributions import poisson

lam = 1.3 * 1140 * 0.007
one_hour = 1 - sum(poisson(k, lam) for k in range(13))
print(f"mean {lam:.1f}; one hour above 12: {one_hour:.3f}")
some = 1 - (1 - one_hour) ** 4
print(f"some of the four hours: {some:.3f}")
