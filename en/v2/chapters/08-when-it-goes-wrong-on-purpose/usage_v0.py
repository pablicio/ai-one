from functions import normalize_id

path = "data/raw/ged/usage/usage_2027-02.csv"
total = 0.0
with open(path, encoding="utf-8") as incoming:
    incoming.readline()                  # skip the header
    for line in incoming:
        date, member_id, kwh = line.strip().split(",")
        key = int(normalize_id(member_id))
        total += float(kwh)
print(total)
