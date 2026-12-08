from pathlib import Path

import pandas as pd

folder = Path("data/raw/inverters/espanola")
parts = [pd.read_csv(path, sep=";", skiprows=1,
                     encoding="latin-1", decimal=",",
                     thousands=".")
         for path in sorted(folder.glob("*.csv"))]
year = pd.concat(parts, ignore_index=True)
print(year.shape)
print(f"{year.memory_usage(deep=True).sum() / 1e6:.0f} MB")
