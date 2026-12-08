import pandas as pd

reg = pd.read_excel("data/raw/member_register.xlsx")
active = reg[reg["Status"] == "Active"]
for kind in ["residential", "commercial", "rural"]:
    usage = active.loc[active["Type"] == kind,
                       "Mean usage (kWh)"]
    zeros = int((usage == 0).sum())
    with_z = usage.mean()
    without = usage.replace(0, pd.NA).mean()
    print(f"{kind:12} {zeros:3} zeros  {with_z:7.1f} -> "
          f"{without:7.1f} kWh")
