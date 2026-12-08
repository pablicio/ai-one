plant = "Española"
day = "02/08/2027"
# kWh of each hour with sun, from 6 a.m. to 6 p.m., dictated by Wesley
total = (88.9 + 304.5 + 561.9 + 682.4 + 969.1 + 998.5
         + 928.1 + 1026.9 + 842.3 + 691.4 + 444.1 + 211.0
         + 22.9)
hours_with_sun = 13
mean = total / hours_with_sun
hit_target = total > 8000

print(f"{plant}, {day}")
print(f"generation for the day: {total:.1f} kWh")
print(f"mean per hour with sun: {mean:.1f} kWh")
print(f"over 8,000 kWh? {hit_target}")
