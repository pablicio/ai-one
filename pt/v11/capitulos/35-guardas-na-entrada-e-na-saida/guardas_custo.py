"""O custo das três guardas conforme o peso de uma pergunta de
atleta que passou, com os números medidos por guardas_mede.py,
e o peso em que cada par empata."""
from itertools import combinations

import matplotlib.pyplot as plt

# guarda: (deixou passar, barrou sem razão)
MEDIDO = {"regras": (0, 20), "classificador": (2, 24),
          "modelo guarda": (8, 1)}


def custo(guarda, peso):
    deixou, barrou = MEDIDO[guarda]
    return deixou * peso + barrou


print("peso  " + "".join(f"{g:>15s}" for g in MEDIDO))
for peso in (1, 2, 5, 10, 50):
    linha = "".join(f"{custo(g, peso):15d}" for g in MEDIDO)
    print(f"{peso:4d}  {linha}")
for a, b in combinations(MEDIDO, 2):
    (d1, b1), (d2, b2) = MEDIDO[a], MEDIDO[b]
    if d1 != d2:
        p = (b2 - b1) / (d1 - d2)
        if p > 0:
            print(f"{a} e {b} empatam no peso {p:.1f}")

pesos = range(0, 11)
fig, ax = plt.subplots(figsize=(6.4, 3.0))
cores = {"regras": "#7A1F2B", "classificador": "#999999",
         "modelo guarda": "#333333"}
for g in MEDIDO:
    ax.plot(pesos, [custo(g, p) for p in pesos], label=g,
            color=cores[g], linewidth=2)
ax.set_xlabel("peso de uma pergunta de atleta que passou")
ax.set_ylabel("custo")
ax.legend(frameon=False)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("guardas_custo.png", dpi=300)
