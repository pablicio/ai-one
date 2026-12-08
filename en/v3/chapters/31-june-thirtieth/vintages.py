import numpy as np
import pandas as pd

from originated import originated

june = pd.read_csv("data/raw/closing_collections.csv")
june = june.merge(originated(), on="application_id")
active = june[june["status"].isin(["current", "late"])]
bad = np.where(active["current_days_past_due"] > 90,
               active["outstanding_balance"], 0)
vintage = active["origination_date"].dt.to_period("Q")

t = pd.DataFrame({"balance": active["outstanding_balance"],
                  "bad": bad})
t = t.groupby(vintage.rename("vintage")).sum()
t["share of bad"] = t["bad"] / t["bad"].sum()
formats = {"balance": "{:,.0f}".format,
           "bad": "{:,.0f}".format,
           "share of bad": "{:.1%}".format}
print(t.to_string(formatters=formats))
