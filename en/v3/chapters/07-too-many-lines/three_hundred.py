from sklearn.metrics import mean_absolute_error

from polynomials import polynomial_model, three_parts

X_train, X_valid, y_train, y_valid = three_parts()
X_300, y_300 = X_train[:300], y_train[:300]
print("deg   error on train  error on validation")
for degree in [1, 3, 5, 7, 9]:
    model = polynomial_model(degree).fit(X_300, y_300)
    train = mean_absolute_error(y_300, model.predict(X_300))
    predicted = model.predict(X_valid)
    valid = mean_absolute_error(y_valid, predicted)
    print(f"{degree:4} {train:15,.0f} {valid:18,.0f}")
