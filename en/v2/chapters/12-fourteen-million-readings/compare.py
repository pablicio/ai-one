import math
import time

import numpy as np

energy = np.load("data/processed/year_readings.npy")

# with lists: one number at a time
start = time.perf_counter()
manufacturer_a = energy[:64].ravel().tolist()
others = energy[64:].ravel().tolist()
total = 0.0
for value in manufacturer_a:
    if not math.isnan(value):
        total += value / 1000           # Wh -> kWh
for value in others:
    if not math.isnan(value):
        total += value
time_list = time.perf_counter() - start

# with the array: the whole calculation at once
start = time.perf_counter()
total_np = (np.nansum(energy[:64]) / 1000
            + np.nansum(energy[64:]))
time_array = time.perf_counter() - start

print(f"lists: {total / 1000:,.3f} MWh")
print(f"array: {total_np / 1000:,.3f} MWh")
print(f"time: {time_list:.2f} s against {time_array:.4f} s")
ratio = time_list / time_array
print(f"the array was {ratio:.0f} times faster")
