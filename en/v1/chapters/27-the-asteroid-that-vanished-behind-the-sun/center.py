from least_squares import descent, closed_form
from sold import grades_and_prices

pairs = grades_and_prices(2026, 200)
mx = sum(x for x, _ in pairs) / len(pairs)
centered = [(x - mx, y) for x, y in pairs]
af, bf = closed_form(centered)
print(f"closed: a = {af:.3f}  b = {bf:.3f}")
for steps in [10, 20, 50, 100]:
    a, b, history = descent(centered, 0.1, steps)
    print(f"{steps:3} steps: a = {a:.3f}  b = {b:.3f}  "
          f"loss {history[-1]:.2f}")
