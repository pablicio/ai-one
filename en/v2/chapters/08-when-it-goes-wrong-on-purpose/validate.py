from validation import InvalidMemberId, check_id

path = "data/raw/ged/usage/usage_2027-02.csv"
rejected = []
total_kwh = 0.0
read = 0
with open(path, encoding="utf-8") as incoming:
    incoming.readline()                  # the header
    for number, line in enumerate(incoming, start=1):
        read += 1
        date, member_id, kwh = line.strip().split(",")
        try:
            check_id(member_id)
            total_kwh += float(kwh)
        except (InvalidMemberId, ValueError) as error:
            rejected.append((number, str(error)))

print(f"{read} rows read, {len(rejected)} rejected")
for number, reason in rejected:
    print(f"  row {number}: {reason}")
print(f"February usage: {total_kwh:,.2f} kWh")
