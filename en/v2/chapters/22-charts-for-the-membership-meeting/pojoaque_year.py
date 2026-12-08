import matplotlib.pyplot as plt
import pandas as pd

year = pd.read_csv("data/processed/daily_generation.csv")
b = year[year["plant"] == "Pojoaque"]
daily = b.groupby("date")["kwh"].sum() / 1000
daily.index = pd.to_datetime(daily.index)
fig, ax = plt.subplots(figsize=(8, 3.5))
ax.plot(daily.index, daily, color="0.7", label="day")
ax.plot(daily.index, daily.rolling(30).mean(), color="0.1",
        label="30-day mean")
ax.set_ylabel("generation (MWh per day)")
ax.legend()
fig.savefig("pojoaque_year.png", dpi=300, bbox_inches="tight")
print(round(daily.max(), 1), round(daily.min(), 1))
