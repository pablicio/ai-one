import pandas as pd

spreadsheet = "data/raw/TRUEUP_FINAL_v7_THIS_TIME.xlsx"
par = pd.read_excel(spreadsheet, sheet_name="Parameters")
column = par["Month's generation (kWh)"]
generation = par.set_index("Plant")[column.name].iloc[:3]
rate = column.iloc[4]

reg = pd.read_excel("data/raw/member_register.xlsx",
                    dtype={"Member ID": "string"})
active = reg[reg["Status"] == "Active"]
trueup = active.assign(
    kwh=(active["Plant"].map(generation)
         * active["Share (%)"] / 100).round(2))
trueup = trueup.assign(amount=(trueup["kwh"] * rate).round(2))

large = trueup.loc[(trueup["Type"] == "commercial")
                   & (trueup["amount"] > 500),
                   ["Name", "Plant", "amount"]]
print(len(large), "businesses with more than $500")
print(large.sort_values("amount", ascending=False).head(4))
print(f"true-up total: $ {trueup['amount'].sum():,.2f}")
