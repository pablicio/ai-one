from datetime import date, timedelta

import numpy as np

energy = np.load("data/processed/year_readings.npy")
energy[:64] /= 1000                 # manufacturer A: Wh -> kWh
energy[energy < 0] = 0              # nighttime consumption does not generate

daily = np.nansum(energy, axis=2)   # kWh by inverter and day
np.save("data/processed/daily.npy", daily)
print("audit table:", daily.shape)

plants = {"Española": daily[:64],
          "Pojoaque": daily[64:110],
          "Tesuque": daily[110:]}
for name, block in plants.items():
    by_day = block.sum(axis=0)
    print(f"{name:17} {by_day.sum() / 1000:7.1f} MWh, "
          f"best day {by_day.max():6.0f} kWh")

espanola = plants["Española"].sum(axis=0)
for i in np.argsort(espanola)[:3]:
    when = date(2026, 3, 1) + timedelta(days=int(i))
    print("weakest day:", when,
          round(float(espanola[i]), 1))
