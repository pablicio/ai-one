import pandas as pd

from policies import policies

test, values, rules = policies()
month = test["origination_date"].dt.strftime("%m/%Y").to_numpy()
target = test["target"].to_numpy()
jussara, _, model, _ = rules.values()

rows = []
for m in pd.unique(month):
    s = month == m
    rows.append({
        "month": m,
        "def. rule": target[s & jussara].mean(),
        "def. model": target[s & model].mean(),
        "profit rule": values[s & jussara].sum(),
        "profit model": values[s & model].sum()})
tab = pd.DataFrame(rows).set_index("month")
print(tab.to_string(formatters={
    "def. rule": "{:.1%}".format,
    "def. model": "{:.1%}".format,
    "profit rule": "{:,.0f}".format,
    "profit model": "{:,.0f}".format}))
