import pandas as pd

file = "data/processed/march_readings.csv"
total = pd.Series(0.0, index=["Española", "Pojoaque",
                             "Tesuque"])
chunks = 0
for chunk in pd.read_csv(file, chunksize=200_000):
    chunks += 1
    positive = chunk["kwh"].clip(lower=0)
    total = total.add(positive.groupby(chunk["plant"]).sum(),
                    fill_value=0)
print(chunks, "chunks of up to 200,000 rows")
print(total.round(1).to_string())
