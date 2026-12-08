import pandas as pd

from revenue_pipeline import (CATEGORICAL, NUMERIC,
                              new_model)
from visits import visits

t = visits()
model = new_model().fit(t[NUMERIC + CATEGORICAL],
                        t["verified_revenue"])
new = pd.DataFrame([
    {"declared_revenue": 3500, "age": 31,
     "business_age_months": 20, "previous_loans": 0,
     "business_type": "phone repair",
     "region": "Gentilly", "channel": "market"},
    {"declared_revenue": 3500, "age": 31,
     "business_age_months": 20, "previous_loans": 0,
     "business_type": "snowballs", "region": "Gentilly",
     "channel": "market"},
])
for i in range(len(new)):
    predicted = model.predict(new.iloc[[i]])[0]
    kind = new["business_type"].iloc[i]
    print(f"{kind:20} $ {predicted:,.2f}")

prepare = model["prepare"]
row = prepare.transform(new.iloc[[0]])
names = prepare.get_feature_names_out()
print()
print("the first customer, after preparation:")
for name, value in zip(names, row.toarray()[0]):
    if value != 0:
        print(f"  {name:42} {value:7.3f}")
