import pandas as pd

from trueup.calculation import RATE
from trueup.reading import read_register

year = pd.read_csv("data/processed/daily_generation.csv")
feb = year[year["date"].str.startswith("2027-02")]
generation = feb.groupby("plant")["kwh"].sum().round(3)

reg = read_register()
active = reg[reg["Status"] == "Active"]
kwh = (active["Plant"].map(generation) * active["Share (%)"] / 100)
trueup = active.assign(amount=(kwh.round(2) * RATE).round(2))
table = trueup.pivot_table(index="Type", values="amount",
                            aggfunc=["count", "sum"],
                            margins=True, margins_name="total")
print(table.round(2))
print(f"sum of the credits: $ {trueup['amount'].sum():,.2f}")
