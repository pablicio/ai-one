from generate_counter import month_sales
from summary import std_dev, mean

ordinary = month_sales(1225, 115)
m, s = mean(ordinary), std_dev(ordinary)
z = [(x - m) / s for x in ordinary]
print(f"mean {mean(z):.6f}, stddev {std_dev(z):.6f}")
above = sum(1 for value in z if abs(value) > 2)
print("more than 2 deviations:", above)
