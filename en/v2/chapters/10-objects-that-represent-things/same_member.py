from openpyxl import load_workbook

from models import Member

file = "data/raw/member_register.xlsx"
sheet = load_workbook(file)["Members"]
by_id = {}
pairs = 0
for row in list(sheet.iter_rows(values_only=True))[1:]:
    c = Member(row[2], row[1], row[3], row[4],
               row[5], row[7])
    if c.member_id in by_id and by_id[c.member_id] == c:
        pairs += 1
    by_id[c.member_id] = c
print(pairs, "pairs of rows are the same member")
