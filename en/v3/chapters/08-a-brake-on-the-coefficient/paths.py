import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import Lasso

from polynomials import polynomial_model, three_parts

X_train, X_valid, y_train, y_valid = three_parts()
A = polynomial_model(4)["prepare"].fit_transform(X_train)
alphas = np.logspace(-1, 3, 30)
paths = []
for alpha in alphas:
    lasso = Lasso(alpha=alpha, max_iter=50_000).fit(A, y_train)
    paths.append(lasso.coef_)
paths = np.array(paths)
alive = (np.abs(paths) > 1e-8).sum(axis=1)
for alpha, n in zip(alphas[::6], alive[::6]):
    print(f"alpha {alpha:8.2f}: {n:2} columns with weight")

fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(alphas, paths, linewidth=0.8)
ax.set_xscale("log")
ax.set_xlabel("alpha (logarithmic scale)")
ax.set_ylabel("coefficient")
ax.set_title("The 93 coefficients, with the brake tightening")
fig.tight_layout()
fig.savefig("caminhos.png", dpi=300)
