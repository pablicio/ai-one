from openpyxl import load_workbook

file = "data/raw/member_register.xlsx"
sheet = load_workbook(file)["Members"]
rows = list(sheet.iter_rows(values_only=True))

header = rows[0]
members = rows[1:]
print(len(members), "rows in the register")
print(header[:5])
print(members[0][:3])

for row in members:
    if row[1] == "Dirceu Alves":
        print(row[0], row[2], row[4], row[7])
