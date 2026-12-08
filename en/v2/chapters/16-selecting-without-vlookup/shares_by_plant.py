import pandas as pd

reg = pd.read_excel("data/raw/member_register.xlsx",
                    dtype={"Member ID": "string"})
active = reg[reg["Status"] == "Active"]
print(active["Plant"].value_counts())
for plant in active["Plant"].unique():
    of_plant = active["Plant"] == plant
    total = active.loc[of_plant, "Share (%)"].sum()
    print(f"{plant:17} {total:9.4f}%")
