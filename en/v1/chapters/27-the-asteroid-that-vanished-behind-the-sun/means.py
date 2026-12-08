from least_squares import closed_form
from sold import grades_and_prices

pairs = grades_and_prices(2026, 200)
a, b = closed_form(pairs)
mx = sum(x for x, _ in pairs) / len(pairs)
my = sum(y for _, y in pairs) / len(pairs)
print(f"means: grade {mx:.3f}, price {my:.3f}")
print(f"line at the mean grade: {a * mx + b:.3f}")
