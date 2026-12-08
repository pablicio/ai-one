from openpyxl import load_workbook

file = "data/raw/member_register.xlsx"
sheet = load_workbook(file)["Members"]
members = list(sheet.iter_rows(values_only=True))[1:]

with_zero = 0
as_number = 0
for row in members:
    if row[7] != "Active":
        continue
    member_id = row[2]
    if not isinstance(member_id, str):
        as_number += 1
    digits = str(member_id).strip().replace(".", "")
    digits = digits.replace("-", "")
    if digits.zfill(11).startswith("0"):
        with_zero += 1
print("active with member ID starting in zero:", with_zero)
print("active with member ID stored as a number:", as_number)
