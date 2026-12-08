import pandas as pd

from trueup.timezone import pojoaque_local
from trueup.generation import days_of_month
from trueup.reading import read_pojoaque

days = ["2027-01-31"] + days_of_month("2027-02") + ["2027-03-01"]
b = read_pojoaque(days)
values = b["energy_kwh"].clip(lower=0).to_numpy()
instants = pojoaque_local(b["start"])
series = pd.Series(values, index=instants)
feb = series[series.index.month == 2]
by_hour = feb.resample("h").sum()
profile = by_hour.groupby(by_hour.index.hour).mean()
print(profile.loc[5:19].round(0).to_string())
afternoon = profile.loc[16:].sum() / profile.sum()
print(f"from 4 p.m. on: {afternoon:.1%} of the day's generation")
