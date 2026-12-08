from sigmoid import sigmoid

for z in range(-4, 5):
    s = sigmoid(z)
    print(f"{z:2d}  {s * (1 - s):.4f}")
