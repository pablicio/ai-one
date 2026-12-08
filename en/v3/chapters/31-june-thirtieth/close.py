import pandas as pd

from originated import originated, covenant

march = pd.read_csv("data/raw/collections.csv")
june = pd.read_csv("data/raw/closing_collections.csv")
june = june.merge(originated(), on="application_id")

for name, c in [("03/12", march), ("06/30", june)]:
    active = c[c["status"].isin(["current", "late"])]
    balance = active["outstanding_balance"].sum()
    print(f"{name}: book of $ {balance:,.0f},"
          f" default {covenant(c):.2%}")
print("covenant: below 6.50%")
