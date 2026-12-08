from demand import demand

p = 89.90
print("       h       forward        centered")
for h in [10, 1, 0.1, 0.01, 1e-3, 1e-5, 1e-8, 1e-11, 1e-13]:
    forward = (demand(p + h) - demand(p)) / h
    centered = (demand(p + h) - demand(p - h)) / (2 * h)
    print(f"{h:8.0e}  {forward:13.10f}  {centered:13.10f}")
