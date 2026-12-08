import numpy as np
from sklearn.linear_model import Ridge

from polynomials import polynomial_model, three_parts

X_train, X_valid, y_train, y_valid = three_parts()
prepare = polynomial_model(4)["prepare"]
A = prepare.fit_transform(X_train)
y = y_train.to_numpy()
alpha = 100.0

# by hand: center the columns and the target, and solve the system
mean_A, mean_y = A.mean(axis=0), y.mean()
Ac, yc = A - mean_A, y - mean_y
I = np.eye(A.shape[1])
b = np.linalg.solve(Ac.T @ Ac + alpha * I, Ac.T @ yc)
b0 = mean_y - mean_A @ b

sk = Ridge(alpha=alpha).fit(A, y)
print(f"{A.shape[1]} columns, alpha = {alpha:g}")
print(f"intercept by hand: {b0:10.4f}")
print(f"intercept sk:      {sk.intercept_:10.4f}")
difference = np.abs(b - sk.coef_).max()
print(f"largest difference in the coefficients: {difference:.1e}")
