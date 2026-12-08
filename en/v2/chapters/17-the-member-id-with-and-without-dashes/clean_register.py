import pandas as pd

from trueup.member_id import check_digits

reg = pd.read_excel("data/raw/member_register.xlsx",
                    dtype={"Member ID": "string"})
reg["id"] = (reg["Member ID"].str.replace(r"\D", "", regex=True)
             .str.zfill(11))

repeated = reg[reg["id"].duplicated(keep=False)]
print(len(repeated), "rows with a repeated member ID")
print(repeated["Status"].value_counts().to_dict())
dirceu = repeated[repeated["id"] == "06041976598"]
print(dirceu[["Code", "Member ID", "Status"]])


def valid(member_id):
    return check_digits(member_id[:9]) == [int(c) for c in member_id[9:]]


print("invalid member IDs:", (~reg["id"].map(valid)).sum())
active = reg[reg["Status"] == "Active"]
same_name = active["Name"].duplicated(keep=False).sum()
print("active with a repeated name:", same_name)
