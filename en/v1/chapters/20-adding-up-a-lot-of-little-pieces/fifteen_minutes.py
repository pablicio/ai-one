from integral import riemann, trapezoid
from promo import sales_per_hour

r = riemann(sales_per_hour, 0, 20, 80)
t = trapezoid(sales_per_hour, 0, 20, 80)
print(f"rectangles: $ {r:.2f} (error of $ {15000 - r:.2f})")
print(f"trapezoids:  $ {t:.2f} (error of $ {15000 - t:.2f})")
