import numpy as np

energy = np.load("data/processed/year_readings.npy")
b = energy[64:110].ravel()
b = np.sort(b[b > 0])[::-1]            # largest to smallest
cumulative = np.cumsum(b)
half = np.searchsorted(cumulative, cumulative[-1] / 2)
print(f"{b.size} intervals with generation")
print(f"half the energy in {half} of them: "
      f"{half / b.size:.1%}")
