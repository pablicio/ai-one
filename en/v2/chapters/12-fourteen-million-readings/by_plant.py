import numpy as np

energy = np.load("data/processed/year_readings.npy")
espanola = np.nansum(energy[:64]) / 1000 / 1000
pojoaque = np.nansum(energy[64:110]) / 1000
tesuque = np.nansum(energy[110:]) / 1000
for name, mwh in [("Española", espanola),
                  ("Pojoaque", pojoaque),
                  ("Tesuque", tesuque)]:
    print(f"{name:17} {mwh:9.3f} MWh")
total = espanola + pojoaque + tesuque
print(f"total             {total:9.3f} MWh")
