import matplotlib.pyplot as plt
import numpy as np

a, b = 0.84, 0.55          # o pixel nas duas espadas


def custo(c):
    """Erro quadrático médio de responder c."""
    return ((a - c) ** 2 + (b - c) ** 2) / 2


for c in (0.55, 0.62, 0.695, 0.77, 0.84):
    print(f"responder {c:.3f}: custo {custo(c):.4f}")

c = np.linspace(0.45, 0.95, 200)
fig, ax = plt.subplots(figsize=(6, 3.2))
ax.plot(c, custo(c))
ax.scatter([a, b], [custo(a), custo(b)], color="C3", zorder=3,
           label="as cores das espadas")
ax.scatter([(a + b) / 2], [custo((a + b) / 2)], color="C2",
           zorder=3, label="a média")
ax.set_xlabel("vermelho respondido pela rede")
ax.set_ylabel("erro quadrático médio")
ax.legend()
fig.tight_layout()
fig.savefig("parabola.png", dpi=300)
