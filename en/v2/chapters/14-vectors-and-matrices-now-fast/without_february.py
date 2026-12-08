import numpy as np

daily = np.load("data/processed/daily.npy")
plants = np.array([daily[:64].sum(axis=0),
                   daily[64:110].sum(axis=0),
                   daily[110:].sum(axis=0)])
keep = np.ones(365, dtype=bool)
keep[345:348] = False
x = plants[:, keep]
x = x - x.mean(axis=1, keepdims=True)
x /= np.linalg.norm(x, axis=1, keepdims=True)
print((x @ x.T).round(4))
