import numpy as np

from losses import cross_entropy, squared, softmax

# outputs of a network for a digit that is a 3 (ten classes)
cases = {"right and sure": 8.0, "right, in doubt": 1.0,
         "wrong, in doubt": -1.0, "wrong and sure": -8.0}
print("case               p(3)    squared  cross-entropy")
for name, score in cases.items():
    z = np.zeros(10)
    z[3] = score
    p3 = softmax(z)[3]
    print(f"{name:18} {p3:5.3f} {squared(z, 3):11.3f}"
          f" {cross_entropy(z, 3):17.3f}")
