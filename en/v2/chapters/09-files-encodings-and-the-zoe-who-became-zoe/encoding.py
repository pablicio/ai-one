import csv
from pathlib import Path

raw = Path("data/raw")
submission = raw / "submissions" / "trueup_2027-02.csv"

# the same file read with the right table and with the wrong one
right = submission.read_text(encoding="utf-8").splitlines()
wrong = submission.read_text(encoding="latin-1").splitlines()
print(right[200].split(";")[1], "|", wrong[200].split(";")[1])
names = [line.split(";")[1] for line in wrong[1:]]
broken = [name for name in names if "Ã" in name]
print(len(broken), "of", len(names), "names broken")

# GED compensation: Latin-1 on the way in, UTF-8 on the way out
source = raw / "ged/compensation/compensation_2027-02.csv"
dest = Path("data/processed") / source.name
dest.parent.mkdir(parents=True, exist_ok=True)
with open(source, encoding="latin-1", newline="") as incoming, \
        open(dest, "w", encoding="utf-8",
             newline="") as outgoing:
    reader = csv.reader(incoming, delimiter=";")
    writer = csv.writer(outgoing, delimiter=";",
                        lineterminator="\n")
    for row in reader:
        writer.writerow(row)
print(dest.name, dest.stat().st_size, "bytes")
print(dest.read_text(encoding="utf-8").splitlines()[2])
