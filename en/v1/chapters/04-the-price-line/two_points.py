def line_from_two_points(x1, y1, x2, y2):
    a = (y2 - y1) / (x2 - x1)
    b = y1 - a * x1
    return a, b


a, b = line_from_two_points(6, 58, 9, 104)
print(f"a = {a:.2f}  b = {b:.2f}")
print(f"grade 7: ${a * 7 + b:.2f}")
a, b = line_from_two_points(5, 45, 10, 120)
print(f"a = {a:.2f}  b = {b:.2f}")
