import pandas as pd

from originated import originated

loans = pd.read_csv("data/raw/loans.csv")
june = pd.read_csv("data/raw/closing_collections.csv")
june = june.merge(originated(), on="application_id")
active = june[june["status"].isin(["current", "late"])]
bad = active[active["current_days_past_due"] > 90]

phone = loans["reference_phone"] == "(71) 98877-1203"
nine = loans.loc[phone, "application_id"]
from_scam = bad[bad["application_id"].isin(nine)]
scam = from_scam["outstanding_balance"].sum()
without = bad["outstanding_balance"].sum() - scam
print(f"bad balance of the scam: $ {scam:,.0f}"
      f" in {len(from_scam)} loans")
print(f"default without the scam: "
      f"{without / active['outstanding_balance'].sum():.2%}")
