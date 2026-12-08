import matplotlib.pyplot as plt
import pandas as pd

from trueup.calculation import RATE
from trueup.reading import read_register

year = pd.read_csv("data/processed/daily_generation.csv")
feb = year[year["date"].str.startswith("2027-02")]
generation = feb.groupby("plant")["kwh"].sum().round(3)
reg = read_register()
active = reg[reg["Status"] == "Active"]
kwh = active["Plant"].map(generation) * active["Share (%)"] / 100
dollars = (kwh.round(2) * RATE).round(2)
fig, axes = plt.subplots(1, 3, figsize=(10, 3))
for ax, bins in zip(axes, [10, 40, 200]):
    counts, _, _ = ax.hist(dollars, bins=bins, color="0.4")
    ax.set_title(f"{bins} bins")
    fullest = int(counts.max())
    print(bins, "bins, the fullest with", fullest)
fig.savefig("bins.png", dpi=300, bbox_inches="tight")
