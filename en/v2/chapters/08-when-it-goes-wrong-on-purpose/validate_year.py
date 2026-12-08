from pathlib import Path

from validation import InvalidMemberId, check_id

folder = Path("data/raw/ged/usage")
for path in sorted(folder.glob("*.csv")):
    read = 0
    bad = 0
    with open(path, encoding="utf-8") as incoming:
        incoming.readline()
        for line in incoming:
            read += 1
            date, member_id, kwh = line.strip().split(",")
            try:
                check_id(member_id)
                float(kwh)
            except (InvalidMemberId, ValueError):
                bad += 1
    print(f"{path.name}  {read:6} read  "
          f"{bad} rejected")
