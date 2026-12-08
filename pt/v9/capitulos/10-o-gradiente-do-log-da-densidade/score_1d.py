import matplotlib.pyplot as plt
import torch

from capivara.mistura import log_densidade, score

for v in (-3.0, -2.0, -1.0, 0.0, 1.0, 2.0, 3.0):
    s = score(torch.tensor([v])).item()
    print(f"x = {v:4.1f}: score {s:6.2f}")

x = torch.linspace(-4, 4, 400)
fig, (a, b) = plt.subplots(2, 1, figsize=(6, 4), sharex=True)
a.plot(x, log_densidade(x).exp())
a.set_ylabel("densidade")
b.plot(x, score(x))
b.axhline(0, color="gray", linewidth=0.8)
b.set_ylabel("score")
b.set_xlabel("x")
fig.tight_layout()
fig.savefig("score_1d.png", dpi=300)
