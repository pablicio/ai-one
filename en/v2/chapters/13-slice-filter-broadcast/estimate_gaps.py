import numpy as np

energy = np.load("data/processed/year_readings.npy")
missing = np.isnan(energy[110])        # holes: the same on all 30
b = np.clip(energy[64:110], 0, None)   # Pojoaque, no < 0
per_kw = b.sum(axis=0) / 1800          # kWh per kW
estimated = (per_kw[missing] * 1200).sum()
print(f"{missing.sum()} intervals without a reading")
print(f"estimate: {estimated:,.0f} kWh")
