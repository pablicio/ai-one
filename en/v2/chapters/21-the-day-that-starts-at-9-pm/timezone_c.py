import pandas as pd

from trueup.reading import read_tesuque

c = read_tesuque("2027-02")
hour = pd.to_datetime(c["timestamp"]).dt.hour
with_sun = c["energy_kwh"] > 0
print("first hour with generation:", hour[with_sun].min())
print("last hour with generation:  ", hour[with_sun].max())
