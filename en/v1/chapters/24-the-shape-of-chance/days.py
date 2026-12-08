import matplotlib.pyplot as plt

from distributions import normal
from generate_counter import month_sales
from summary import std_dev, mean

totals = [sum(month_sales(day, 30)) for day in range(2000)]
m, s = mean(totals), std_dev(totals)
print(f"Saturday of 30 sales: mean {m:.0f}, stddev {s:.0f}")
inside = sum(1 for t in totals if abs(t - m) < 2 * s) / 2000
print(f"Saturdays within 2 stddevs of the mean: {inside:.3f}")

xs = [m - 4 * s + i * s / 10 for i in range(81)]
plt.figure(figsize=(6, 3.5))
plt.hist(totals, bins=40, density=True, color="0.85",
         edgecolor="0.4")
plt.plot(xs, [normal(x, m, s) for x in xs])
plt.xlabel("revenue of a Saturday of 30 sales ($)")
plt.ylabel("density")
plt.savefig("dias.png", dpi=300, bbox_inches="tight")
