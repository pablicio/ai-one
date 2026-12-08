import hashlib
from pathlib import Path

raw = Path("data/raw")
files = [p for p in raw.rglob("*") if p.is_file()]
print(len(files), "files")
for name in ["member_register.xlsx",
             "TRUEUP_FINAL_v7_THIS_TIME.xlsx",
             "submissions/trueup_2027-02.csv"]:
    digest = hashlib.sha256((raw / name).read_bytes())
    print(digest.hexdigest()[:16], name)
