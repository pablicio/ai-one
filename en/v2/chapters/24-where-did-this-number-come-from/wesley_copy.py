import shutil
from pathlib import Path

import openpyxl

# the folder Wesley carries on the plant laptop
raw = Path("data/raw")
copy = Path("data/wesley_copy")
(copy / "submissions").mkdir(parents=True, exist_ok=True)
for month in ["2027-01", "2027-02"]:
    name = f"submissions/trueup_{month}.csv"
    shutil.copy(raw / name, copy / name)

# the register, he opened to check a name and saved,
# without changing any cell
name = "member_register.xlsx"
book = openpyxl.load_workbook(raw / name)
book.save(copy / name)
print("Wesley's copy in data/wesley_copy/")
