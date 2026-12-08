from openpyxl import load_workbook

GENERATION = 126809.824     # kWh from Tesuque in February
RATE = 0.9412               # $ per kWh

file = "data/raw/member_register.xlsx"
sheet = load_workbook(file)["Members"]
members = list(sheet.iter_rows(values_only=True))[1:]

tesuque = [r for r in members
           if r[4] == "Tesuque" and r[7] == "Active"]
print(len(tesuque), "active members in Tesuque")

total = 0
by_type = {"residential": 0, "commercial": 0, "rural": 0}
for i, row in enumerate(tesuque, start=1):
    name, kind, share = row[1], row[3], row[5]
    kwh = round(GENERATION * share / 100, 2)
    total += kwh
    by_type[kind] += kwh
    if i <= 5:
        dollars = round(kwh * RATE, 2)
        print(f"{i}. {name:26} {share:6.4f}% {kwh:7.2f} kWh "
              f"$ {dollars:7.2f}")

for kind, kwh in by_type.items():
    print(f"{kind:12} {kwh:10.2f} kWh")
print(f"sum of credits: {total:.2f} kWh")
print(f"month's generation: {GENERATION:.2f} kWh")
print(f"leftover:           {GENERATION - total:.3f} kWh")
