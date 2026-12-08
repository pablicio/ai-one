import numpy as np

for time in range(2):
    generator = np.random.default_rng(2027_04)
    chosen = generator.choice(140, size=10, replace=False)
    print(np.sort(chosen))
