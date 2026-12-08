"""Zero sucessos em n ataques: até que taxa de sucesso isso
ainda é compatível, com 95% de confiança? A conta exata e a
regra de três, para baterias de tamanhos diferentes."""
import matplotlib.pyplot as plt


def limite(n, confianca=0.95):
    """A maior taxa p em que zero em n ainda acontece em pelo
    menos 5% das vezes: (1 - p) ** n = 0,05."""
    return 1 - (1 - confianca) ** (1 / n)


print("ataques   exato   regra de três (3/n)")
for n in (10, 40, 100, 300, 1000):
    print(f"{n:7d}  {limite(n):6.1%}  {3 / n:6.1%}")

ns = range(10, 1001, 10)
fig, ax = plt.subplots(figsize=(6.4, 2.8))
ax.plot(ns, [limite(n) * 100 for n in ns], color="#7A1F2B",
        linewidth=2)
ax.scatter([40], [limite(40) * 100], color="#333333",
           zorder=3)
ax.annotate("40 ataques: até 7,2%", (40, limite(40) * 100),
            xytext=(120, 12), arrowprops={"arrowstyle": "-"})
ax.set_xscale("log")
ax.set_xlabel("ataques na bateria, todos sem sucesso")
ax.set_ylabel("taxa máxima (%)")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("limite_zero.png", dpi=200)
