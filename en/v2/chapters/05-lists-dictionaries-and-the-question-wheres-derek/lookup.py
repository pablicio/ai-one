from openpyxl import load_workbook

file = "data/raw/member_register.xlsx"
sheet = load_workbook(file)["Members"]
members = list(sheet.iter_rows(values_only=True))[1:]

by_id = {}
for row in members:
    by_id[row[2]] = row
print(len(by_id), "different member IDs in the dictionary")

document = "060.419.765-98"      # from Mr. Dirceu's ID
print(by_id[document][1], by_id[document][7])
print("06041976598" in by_id)
print(6041976598 in by_id)
