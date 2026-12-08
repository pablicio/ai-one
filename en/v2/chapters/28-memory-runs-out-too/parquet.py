import time
from pathlib import Path

import pandas as pd

from trueup.readings import month_readings

readings = month_readings("2027-03")
dest = Path("data/processed/march_readings.parquet")
readings.to_parquet(dest)
print(f"in Parquet: {dest.stat().st_size / 1e6:.1f} MB")

back = pd.read_parquet(dest)
same = (back.dtypes == readings.dtypes).all()
print("same types:", same)
print("same data:", back.equals(readings))

for file in ["march_readings.csv",
                "march_readings.parquet"]:
    path = Path("data/processed") / file
    start = time.perf_counter()
    if path.suffix == ".csv":
        pd.read_csv(path)
    else:
        pd.read_parquet(path)
    seconds = time.perf_counter() - start
    print(f"{file:24} {seconds:.3f} s")
