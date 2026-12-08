"""Four past exams: who missed the test."""
from pathlib import Path

import numpy as np
import pandas as pd

CITIES = ["Athens", "Nelsonville", "Logan",
          "Chillicothe", "McArthur", "Glouster", "Albany",
          "Lancaster"]
FRACTION = [0.40, 0.10, 0.10, 0.10, 0.07, 0.08, 0.07, 0.08]
CITY_WEIGHT = [0.0, 0.3, 0.1, -0.2, 0.5, 0.4, 0.2, -0.1]
SITTINGS = {"winter 2025": 24_000, "summer 2025": 22_000,
            "winter 2026": 24_000, "summer 2026": 22_000}

rng = np.random.default_rng(27)
parts = []
for sitting, n in SITTINGS.items():
    c = rng.choice(len(CITIES), n, p=FRACTION)
    df = pd.DataFrame({
        "sitting": sitting,
        "city": np.array(CITIES)[c],
        "age": (16 + rng.gamma(2.0, 2.5, n)).round(),
        "distance_km": rng.lognormal(1.8, 1, n).round(1),
        "practice": rng.random(n) < 0.15,
        "waived": rng.random(n) < 0.3,
        "days_before_deadline": rng.integers(0, 60, n),
        "competition": rng.lognormal(1.8, .7, n).round(1),
    })
    summer = sitting.startswith("summer")
    z = (-2.3 + np.array(CITY_WEIGHT)[c]
         + 1.6 * (df["distance_km"] > 40)
         + 0.9 * df["waived"]
         + 1.3 * (df["practice"] & summer)
         + 0.8 * (df["days_before_deadline"] < 3)
         - 0.5 * (df["competition"] > 15)
         + 0.7 * (df["age"] > 30))
    df["missed"] = rng.random(n) < 1 / (1 + np.exp(-z))
    parts.append(df)

table = pd.concat(parts, ignore_index=True)
Path("data").mkdir(exist_ok=True)
table.to_csv("data/no_show.csv", index=False)
summary = table.groupby("sitting", sort=False)["missed"]
print(summary.agg(["size", "mean"]).round(3))
