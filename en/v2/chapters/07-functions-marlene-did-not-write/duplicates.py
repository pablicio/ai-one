from openpyxl import load_workbook

from functions import normalize_id

file = "data/raw/member_register.xlsx"
sheet = load_workbook(file)["Members"]
members = list(sheet.iter_rows(values_only=True))[1:]

times = {}
for row in members:
    member_id = normalize_id(row[2])
    times[member_id] = times.get(member_id, 0) + 1
repeated = [i for i, n in times.items() if n > 1]
print(len(members), "rows")
print(len(times), "different member IDs")
print(len(repeated), "member IDs in more than one row")
