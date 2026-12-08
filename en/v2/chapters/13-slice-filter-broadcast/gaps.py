import numpy as np

energy = np.load("data/processed/year_readings.npy")
gaps_day = np.isnan(energy[110:]).sum(axis=(0, 2))
month_start = [0, 31, 61, 92, 122, 153, 184, 214, 245, 275,
               306, 337, 365]
months = ["Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep",
          "Oct", "Nov", "Dec", "Jan", "Feb"]
for name, a, b in zip(months, month_start, month_start[1:]):
    total = int(gaps_day[a:b].sum())
    if total:
        print(name, total, "readings missing")
