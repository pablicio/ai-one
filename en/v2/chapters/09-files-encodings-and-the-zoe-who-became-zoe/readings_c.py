import csv

folder = "data/raw/inverters/tesuque/"
path = folder + "tesuque_2027-02.csv"
count = {}
with open(path, encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f):
        inverter = row["inverter"]
        count[inverter] = count.get(inverter, 0) + 1
for inverter in list(count)[:3]:
    print(inverter, count[inverter])
print(len(count), "inverters,", sum(count.values()),
      "readings")
