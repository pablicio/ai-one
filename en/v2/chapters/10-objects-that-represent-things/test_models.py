from openpyxl import load_workbook

from models import Member, Reading

file = "data/raw/member_register.xlsx"
sheet = load_workbook(file)["Members"]
dirceus = []
for row in list(sheet.iter_rows(values_only=True))[1:]:
    if row[1] == "Dirceu Alves" and row[4] == "Tesuque":
        dirceus.append(Member(member_id=row[2], name=row[1],
                              kind=row[3], plant=row[4],
                              share_pct=row[5],
                              status=row[7]))

old, new = dirceus
print(old.member_id, old.status, old.share_pct)
print(new.member_id, new.status, new.share_pct)
print("are they the same member?", old == new)
print("February credit:", new.credit(126809.824))

noon = Reading("Española", "INV-10",
               "10/02/2027 12:00", 1.0473)
print(noon.plausible(power_kw=39.0625))
