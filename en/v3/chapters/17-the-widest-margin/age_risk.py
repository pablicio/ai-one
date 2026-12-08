import pandas as pd

from risk.data import table, train_valid

train, _ = train_valid(table())
edges = [18, 22, 25, 30, 40, 50, 60, 65, 80]
bins = pd.cut(train["age"], edges)
rate = train.groupby(bins, observed=True)["target"].mean()
print((rate * 100).round(1).to_string())
