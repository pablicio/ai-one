# Order 1,884, SUMMER10 campaign: 10% off the records, shipping in full
subtotal = 89.90 + 64.50 + 120.00
discount = subtotal * 0.10
shipping = 23.40
total = subtotal - discount + shipping

print(f"Subtotal: ${subtotal:.2f}")
print(f"Discount: ${discount:.2f}")
print(f"Shipping: ${shipping:.2f}")
print(f"Total:    ${total:.2f}")
