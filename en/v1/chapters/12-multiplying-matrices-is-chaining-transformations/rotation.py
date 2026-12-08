import math

from matrix import matrix_times_vector, multiply


def rotation(degrees):
    t = math.radians(degrees)
    return [[math.cos(t), -math.sin(t)],
            [math.sin(t), math.cos(t)]]


print(matrix_times_vector(rotation(45), [1, 0]))
print(multiply(rotation(45), rotation(45)))
