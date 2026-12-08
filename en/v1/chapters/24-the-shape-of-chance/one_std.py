from distributions import normal
from generate_counter import month_sales
from integral import trapezoid
from summary import std_dev, mean

totals = [sum(month_sales(day, 30)) for day in range(2000)]
m, s = mean(totals), std_dev(totals)
inside = sum(1 for t in totals if abs(t - m) < s) / len(totals)
expected = trapezoid(lambda x: normal(x, m, s),
                    m - s, m + s, 1000)
print(f"simulation: {inside:.3f}  normal: {expected:.3f}")
