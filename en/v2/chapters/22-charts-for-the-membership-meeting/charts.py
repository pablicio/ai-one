import matplotlib.pyplot as plt
import pandas as pd

from trueup.calculation import RATE
from trueup.generation import daily_generation
from trueup.reading import read_register

year = pd.read_csv("data/processed/daily_generation.csv")
year["month"] = year["date"].str[:7]
monthly = year.pivot_table(index="month", columns="plant",
                         values="kwh", aggfunc="sum") / 1000

# 1. each month's generation, stacked by plant
fig, ax = plt.subplots(figsize=(8, 4))
monthly.plot.bar(stacked=True, ax=ax, width=0.8)
ax.set_xlabel("")
ax.set_ylabel("generation (MWh)")
ax.set_title("Monthly generation, from March 2026 to February 2027")
ax.legend(loc="upper left", bbox_to_anchor=(1, 1))
fig.savefig("monthly.png", dpi=300, bbox_inches="tight")

# 2. March against March, with two vertical axes
march_2027 = daily_generation("2027-03")["kwh"].sum() / 1000
march = [monthly.loc["2026-03"].sum(), march_2027]
fig, (left, right) = plt.subplots(1, 2, figsize=(8, 3.5))
for ax, minimum in [(left, 680), (right, 0)]:
    ax.bar(["Mar/2026", "Mar/2027"], march, color="0.4")
    ax.set_ylim(minimum, 720)
    ax.set_ylabel("MWh")
    ax.set_title(f"axis from {minimum}")
fig.savefig("march.png", dpi=300, bbox_inches="tight")
print(f"March: {march[0]:.1f} -> {march[1]:.1f} MWh, "
      f"{march[1] / march[0] - 1:+.1%}")

# 3. each member's February credit, corrected
feb = year[year["month"] == "2027-02"]
generation = feb.groupby("plant")["kwh"].sum().round(3)
reg = read_register()
active = reg[reg["Status"] == "Active"]
kwh = (active["Plant"].map(generation) * active["Share (%)"] / 100)
dollars = (kwh.round(2) * RATE).round(2)
fig, ax = plt.subplots(figsize=(7, 3.5))
ax.hist(dollars, bins=40, color="0.4")
ax.set_xlabel("February credit ($)")
ax.set_ylabel("members")
fig.savefig("credits.png", dpi=300, bbox_inches="tight")
print(f"median ${dollars.median():.2f}, "
      f"largest ${dollars.max():.2f}")
