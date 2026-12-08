import math

from sigmoid import sigmoid

for z in [0.5, 1, 2, 3]:
    print(z, math.isclose(sigmoid(-z), 1 - sigmoid(z)))
