import math

from customers import read_customers
from distances import distance
from similarity import cosine

names, purchases = read_customers("customers.csv")
lindalva = purchases[0]

print("customer      distance  cosine  angle")
for name, v in zip(names[1:], purchases[1:]):
    c = cosine(lindalva, v)
    angle = math.degrees(math.acos(min(c, 1.0)))
    d = distance(lindalva, v)
    print(f"{name:13s} {d:10.2f} {c:8.3f} {angle:6.1f}°")
