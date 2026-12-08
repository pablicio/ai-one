from openpyxl import load_workbook

file = "data/raw/member_register.xlsx"
sheet = load_workbook(file)["Members"]
members = list(sheet.iter_rows(values_only=True))[1:]

shares = [r[5] for r in members
          if r[4] == "Tesuque" and r[7] == "Active"
          and r[3] == "commercial"]
total = sum(shares)
print(len(shares), "businesses")
print(f"share summed: {total:.4f}%")
print(f"credit: {126809.824 * total / 100:.2f} kWh")
