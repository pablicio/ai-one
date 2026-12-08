import numpy as np

generator = np.random.default_rng(2027_04)
drawn = generator.choice(140, size=10, replace=False)
chosen = np.sort(drawn)
rest = np.where(chosen < 110, "Pojoaque", "Tesuque")
plant = np.where(chosen < 64, "Española", rest)
for number, name in zip(chosen, plant):
    print(int(number), name)
