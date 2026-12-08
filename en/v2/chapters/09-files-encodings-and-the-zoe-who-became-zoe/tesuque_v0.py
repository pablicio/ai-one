import csv

folder = "data/raw/inverters/tesuque/"
path = folder + "tesuque_2027-02.csv"
with open(path, encoding="utf-8", newline="") as incoming:
    reader = csv.DictReader(incoming)
    first = next(reader)
print(first["timestamp"])
