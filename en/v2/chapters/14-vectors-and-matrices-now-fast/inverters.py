import numpy as np

daily = np.load("data/processed/daily.npy")
norms = np.linalg.norm(daily, axis=1, keepdims=True)
unit = daily / norms
sim = unit @ unit.T          # 140 x 140
print("similarity matrix:", sim.shape)

plants = [("Española", 0, 64),
          ("Pojoaque", 64, 110),
          ("Tesuque", 110, 140)]
for name, a, b in plants:
    block = sim[a:b, a:b]
    mean = (block.sum(axis=1) - 1) / (b - a - 1)
    k = int(mean.argmin())
    stopped = int((daily[a + k] < 1).sum())
    print(f"{name:17} inverter {a + k:3}: {mean[k]:.4f} "
          f"(median {np.median(mean):.4f}), "
          f"{stopped} days stopped")
