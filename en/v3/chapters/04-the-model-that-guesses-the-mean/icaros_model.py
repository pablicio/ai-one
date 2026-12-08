from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.metrics import mean_absolute_error

from visits import NUMBERS, visits

t = visits()
X, y = t[NUMBERS], t["verified_revenue"]
model = HistGradientBoostingRegressor(
    max_iter=500, learning_rate=0.3, max_leaf_nodes=None,
    max_depth=None, min_samples_leaf=1, early_stopping=False,
    random_state=0)
model.fit(X, y)
error = mean_absolute_error(y, model.predict(X))
print(f"{len(t):,} visits, mean error of $ {error:,.2f}")
