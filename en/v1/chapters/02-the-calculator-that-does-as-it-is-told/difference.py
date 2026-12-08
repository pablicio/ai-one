spreadsheet = 89.90 + 64.50 + 120.00 * 0.9 + 23.40
correct = (89.90 + 64.50 + 120.00) * 0.9 + 23.40
difference = spreadsheet - correct
from_records = (89.90 + 64.50) * 0.10
print(f"Difference from the totals: ${difference:.2f}")
print(f"Discount that was missing:  ${from_records:.2f}")
