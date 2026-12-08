from two_levers import profit

best = (0, 0, 0)
for i in range(121):
    p = 60 + 0.5 * i
    for a in range(0, 2001, 5):
        value = profit(p, a)
        if value > best[0]:
            best = (value, p, a)
print(f"price $ {best[1]:.2f}, ads $ {best[2]}, "
      f"profit $ {best[0]:.2f}")
