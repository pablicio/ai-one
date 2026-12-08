import random

random.seed(7)
p = 116 / 2840
count = [0] * 11
for _ in range(1000):
    purchases = 0
    for _ in range(10):
        if random.random() < p:
            purchases += 1
    count[purchases] += 1
print("no purchases:  ", count[0])
print("one purchase:  ", count[1])
print("two or more:   ", sum(count[2:]))
