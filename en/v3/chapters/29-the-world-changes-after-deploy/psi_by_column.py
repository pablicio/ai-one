from pandas.api.types import is_numeric_dtype

from in_production import applications, reference
from risk.champion import FINAL_COLUMNS
from risk.monitor import status, psi, psi_categories

ref = reference()
p = applications()
fest = p[p["origination_date"] >= "2027-05-10"]

rows = []
for c in FINAL_COLUMNS:
    number = is_numeric_dtype(ref[c]) and ref[c].dtype != bool
    if number:
        value = psi(ref[c], fest[c])
    else:
        value = psi_categories(ref[c], fest[c])
    rows.append((value, c))
print("column                  PSI  status")
for value, c in sorted(rows, reverse=True):
    print(f"{c:22} {value:5.2f}  {status(value)}")
