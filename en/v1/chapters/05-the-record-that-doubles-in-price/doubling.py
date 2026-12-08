year_rate = (9000 / 2400) ** (1 / 7) - 1
month_rate = (1 + year_rate) ** (1 / 12) - 1

value = 2400.0
months = 0
while value < 2 * 2400:
    value = value * (1 + month_rate)
    months += 1

print(f"monthly rate: {month_rate * 100:.3f}%")
print(f"doubled in {months} months ({months / 12:.2f} years)")
print(f"rule of 72: {72 / (year_rate * 100):.2f} years")
