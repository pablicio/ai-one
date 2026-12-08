import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance

from risk.data import table, train_valid
from risk.models import NUMERIC

t = table()
# the phone as a number: (71) 3375-2210 becomes 33752210
digits = t["reference_phone"].str.replace(r"\D", "",
                                          regex=True)
t["phone"] = digits.str[2:].astype(int)
COLUMNS = NUMERIC + ["phone"]
train, valid = train_valid(t)

forest = RandomForestClassifier(n_estimators=500,
                                min_samples_leaf=5,
                                n_jobs=-1, random_state=0)
forest.fit(train[COLUMNS], train["target"])
impurity = pd.Series(forest.feature_importances_, COLUMNS)

r = permutation_importance(forest, valid[COLUMNS],
                           valid["target"], scoring="roc_auc",
                           n_repeats=5, n_jobs=-1,
                           random_state=0)
loss = pd.Series(r.importances_mean, COLUMNS)

listing = pd.DataFrame({
    "impurity": impurity.rank(ascending=False).astype(int),
    "permutation": loss.rank(ascending=False).astype(int),
    "AUC loss": loss.round(4)})
print(listing.sort_values("impurity").to_string())
