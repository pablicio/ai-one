from sklearn.metrics import mean_absolute_error

from polynomials import polynomial_model, three_parts

X_train, X_valid, y_train, y_valid = three_parts()
print("customers  error on validation, degree 4")
for n in [300, 600, 900, 1350]:
    model = polynomial_model(4)
    model.fit(X_train[:n], y_train[:n])
    predicted = model.predict(X_valid)
    error = mean_absolute_error(y_valid, predicted)
    print(f"{n:8} {error:26,.0f}")
