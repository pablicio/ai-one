import math

year_rate = (9000 / 2400) ** (1 / 7) - 1
month_rate = (1 + year_rate) ** (1 / 12) - 1
months = math.log(2) / math.log(1 + month_rate)
print(f"exact months: {months:.2f}")
print(f"first whole month: {math.ceil(months)}")
