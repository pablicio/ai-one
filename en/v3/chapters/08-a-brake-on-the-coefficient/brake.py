import numpy as np
from sklearn.linear_model import Lasso, Ridge
from sklearn.metrics import mean_absolute_error

from polynomials import polynomial_model, three_parts

X_train, X_valid, y_train, y_valid = three_parts()
none = polynomial_model(4).fit(X_train, y_train)
error = mean_absolute_error(y_valid, none.predict(X_valid))
print(f"no brake: error on validation $ {error:,.0f}")
print()
print("model  alpha  error on validation  zeroed  sum of |b|")
for name, cls in [("Ridge", Ridge), ("Lasso", Lasso)]:
    for alpha in [1, 10, 100, 1000]:
        model = polynomial_model(4)
        model.set_params(regression=cls(alpha=alpha,
                                        max_iter=50_000))
        model.fit(X_train, y_train)
        b = model["regression"].coef_
        error = mean_absolute_error(y_valid,
                                    model.predict(X_valid))
        zeroed = int((np.abs(b) < 1e-8).sum())
        print(f"{name:6} {alpha:5} {error:18,.0f} {zeroed:8}"
              f" {np.abs(b).sum():13,.0f}")
