import numpy as np
from sklearn.linear_model import Lasso

from polynomials import polynomial_model, three_parts

X_train, X_valid, y_train, y_valid = three_parts()
model = polynomial_model(4)
model.set_params(regression=Lasso(alpha=10, max_iter=50_000))
model.fit(X_train, y_train)
names = model["prepare"].get_feature_names_out()
b = model["regression"].coef_
order = np.argsort(-np.abs(b))
for i in order[:8]:
    name = names[i].split("__")[1]
    print(f"{name:38} {b[i]:9.1f}")
