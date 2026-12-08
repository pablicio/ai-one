from openpyxl import load_workbook

file = "data/raw/member_register.xlsx"
sheet = load_workbook(file)["Members"]
members = list(sheet.iter_rows(values_only=True))[1:]

shares = sorted([r[5] for r in members
                 if r[4] == "Tesuque" and r[7] == "Active"],
                reverse=True)
total = 0
n = 0
while total < 50:
    total += shares[n]
    n += 1
print(n, "of", len(shares), "members add up to",
      round(total, 2), "%")
