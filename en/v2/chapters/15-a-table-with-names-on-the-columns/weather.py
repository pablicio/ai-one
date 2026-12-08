import pandas as pd

weather = pd.read_csv("data/raw/weather_espanola.csv")
print(weather.shape)
print(weather[["irradiance_w_m2", "rain_mm"]].describe()
      .round(1))
