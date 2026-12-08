import pandas as pd

year = pd.read_csv("data/processed/daily_generation.csv")
by_plant_day = year.groupby(["plant", "date"])["kwh"]
day_mean = by_plant_day.transform("mean")
weak = year[year["kwh"] < day_mean / 2]
print(weak.groupby("plant").size())
print(weak.groupby("plant")["inverter"].nunique())
