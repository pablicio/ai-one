import pandas as pd

reg = pd.read_excel("data/raw/member_register.xlsx",
                    dtype={"Member ID": "string"})
reg["id"] = (reg["Member ID"].str.replace(r"\D", "", regex=True)
             .str.zfill(11))
repeated = reg[reg["id"].duplicated(keep=False)]
inactive = repeated[repeated["Status"] == "Inactive"]
active = repeated[repeated["Status"] == "Active"]
active_code = active.set_index("id")["Code"]
pairs = inactive[["id", "Name", "Code"]].assign(
    active=inactive["id"].map(active_code))
first = pairs.sort_values("Code").head(3)
print(first.to_string(index=False))
