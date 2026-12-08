from trueup.reading import read_espanola

a = read_espanola("2027-02")
day = a[(a["Date"] == "10/02/2027")
        & (a["Inverter"] == "INV-12")]
until_the_photo = day[day["Time"] < "14:35"]
total = until_the_photo["Energy"].sum()
print(f"file sum until 2:35 p.m.: {total:.4f}")
print(f"if they were Wh:  {total / 1000:.4f} kWh")
print(f"if they were kWh: {total:.1f} kWh   (display: 103.0 kWh)")
