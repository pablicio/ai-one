from openpyxl import load_workbook

file = "data/raw/member_register.xlsx"
sheet = load_workbook(file)["Members"]
members = list(sheet.iter_rows(values_only=True))[1:]

count = {}
for row in members:
    status = row[7]
    count[status] = count.get(status, 0) + 1
print(count)
