import numpy as np
from sklearn.linear_model import LinearRegression

from visits import visits

t = visits()
x = t["declared_revenue"].to_numpy()
y = t["verified_revenue"].to_numpy()

# least squares by hand, with the formulas from volume 1
b = (np.sum((x - x.mean()) * (y - y.mean()))
     / np.sum((x - x.mean()) ** 2))
a = y.mean() - b * x.mean()
print(f"by hand:      {a:8.2f} + {b:.4f} x declared")

X = t[["declared_revenue"]]
model = LinearRegression().fit(X, y)
a2, b2 = model.intercept_, model.coef_[0]
print(f"scikit-learn: {a2:8.2f} + {b2:.4f} x declared")
