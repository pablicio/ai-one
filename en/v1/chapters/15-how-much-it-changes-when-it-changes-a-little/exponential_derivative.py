from demand import demand

h = 0.001
for p in [60, 89.90, 120]:
    numeric = (demand(p + h) - demand(p - h)) / (2 * h)
    exact = -0.02 * demand(p)
    print(f"{p:6.2f}  {numeric:.6f}  {exact:.6f}")
