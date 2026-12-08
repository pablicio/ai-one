import matplotlib.pyplot as plt
import numpy as np

T0, r, a = 19.2, 1.0, 5.0      # minutos
for p in (0.05, 0.07, 0.10, 0.20, 0.50):
    print(f"aproveitamento {p:4.0%}: "
          f"{r / p + a:5.1f} minutos por item")

p = np.linspace(0.03, 0.6, 300)
fig, ax = plt.subplots(figsize=(6, 3.2))
ax.plot(100 * p, r / p + a, label="com o gerador")
ax.axhline(T0, color="C3", ls="--", label="desenhando do zero")
ax.axvline(100 * r / (T0 - a), color="gray", lw=0.8)
ax.set_xlabel("aproveitamento p (%)")
ax.set_ylabel("minutos por item aprovado")
ax.set_ylim(0, 40)
ax.legend()
fig.tight_layout()
fig.savefig("custo.png", dpi=300)
