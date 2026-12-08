import matplotlib.pyplot as plt
import numpy as np

a, b = 0.3, 0.1     # a chance do sprite nos dados e no gerador


def nota_total(y):
    """O que o perito ganha dando a nota y a esse sprite."""
    return a * np.log(y) + b * np.log(1 - y)


for y in (0.25, 0.5, 0.75, 0.9):
    print(f"nota {y:.2f}: ganho {nota_total(y):+.4f}")

y = np.linspace(0.02, 0.98, 300)
fig, ax = plt.subplots(figsize=(6, 3.2))
ax.plot(y, nota_total(y))
ax.axvline(a / (a + b), color="C2", ls="--",
           label="a / (a + b) = 0,75")
ax.set_xlabel("nota que o perito dá ao sprite")
ax.set_ylabel("ganho do perito")
ax.legend()
fig.tight_layout()
fig.savefig("juiz_otimo.png", dpi=300)
