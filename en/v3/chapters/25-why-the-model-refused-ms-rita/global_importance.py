import pandas as pd
from sklearn.inspection import permutation_importance

from risk.champion import FINAL_COLUMNS, trained
from risk.data import seal, table
from risk.purpose import with_debt

model = trained()
unlocked, _ = seal(with_debt(table()))
r = permutation_importance(model, unlocked[FINAL_COLUMNS],
                           unlocked["target"], scoring="roc_auc",
                           n_repeats=5, random_state=0)
loss = pd.Series(r.importances_mean, FINAL_COLUMNS)
print("AUC loss when shuffled")
print(loss.sort_values(ascending=False).round(4).to_string())
