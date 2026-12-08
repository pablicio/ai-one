from datetime import date, timedelta

import numpy as np

daily = np.load("data/processed/daily.npy")
power = np.array([2500 / 64] * 64 + [1800 / 46] * 46
                 + [1200 / 30] * 30)
factor = daily / (power[:, None] * 24) * 100
for name, a, b in [("Española", 0, 64),
                   ("Pojoaque", 64, 110),
                   ("Tesuque", 110, 140)]:
    mean = factor[a:b].mean(axis=0)
    i = int(mean.argmax())
    when = date(2026, 3, 1) + timedelta(days=i)
    print(f"{name:17} {when}  {mean[i]:.1f}%")
