import matplotlib.pyplot as plt
from sklearn.metrics import mean_absolute_error

from polynomials import polynomial_model, three_parts

X_train, X_valid, y_train, y_valid = three_parts()
print(f"train: {len(X_train)}   validation: {len(X_valid)}")
print("deg   columns  error on train  error on validation")
degrees, on_train, on_valid = range(1, 10), [], []
for degree in degrees:
    model = polynomial_model(degree).fit(X_train, y_train)
    columns = len(model["prepare"].get_feature_names_out())
    on_train.append(mean_absolute_error(
        y_train, model.predict(X_train)))
    on_valid.append(mean_absolute_error(
        y_valid, model.predict(X_valid)))
    print(f"{degree:4} {columns:8} {on_train[-1]:15,.0f}"
          f" {on_valid[-1]:18,.0f}")

fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(degrees, on_train, marker="o", label="train")
ax.plot(degrees, on_valid, marker="o", label="validation")
ax.set_ylim(0, 2000)
ax.set_xlabel("degree of the terms")
ax.set_ylabel("mean absolute error ($)")
ax.set_title("Revenue validation curve")
ax.legend()
fig.tight_layout()
fig.savefig("curve.png", dpi=300)
