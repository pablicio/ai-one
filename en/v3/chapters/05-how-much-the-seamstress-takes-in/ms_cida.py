import pandas as pd
from sklearn.linear_model import LinearRegression

from visits import visits

COLUMNS = ["declared_revenue", "age",
           "business_age_months", "previous_loans"]

t = visits()
model = LinearRegression().fit(t[COLUMNS],
                               t["verified_revenue"])
loans = pd.read_csv("data/raw/loans.csv")
cida = loans[loans["customer_id"] == "C00000"].tail(1)
predicted = model.predict(cida[COLUMNS])[0]
for column in COLUMNS:
    print(f"{column:24} {cida[column].iloc[0]:>8}")
print(f"declared revenue: $ "
      f"{cida['declared_revenue'].iloc[0]:,.2f}")
print(f"predicted revenue:  $ {predicted:,.2f}")
