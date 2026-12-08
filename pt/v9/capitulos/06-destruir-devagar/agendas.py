import matplotlib.pyplot as plt

from capivara.difusao import agenda_cosseno, agenda_linear

linear, cosseno = agenda_linear(), agenda_cosseno()
print("passo   quanto sobra do sprite: linear  cosseno")
for t in (0, 100, 250, 500, 750, 1000):
    print(f"{t:5d} {linear[t] ** 0.5:30.3f} "
          f"{cosseno[t] ** 0.5:8.3f}")

fig, ax = plt.subplots(figsize=(6, 3))
ax.plot(linear ** 0.5, label="linear")
ax.plot(cosseno ** 0.5, label="cosseno", linestyle="--")
ax.set_xlabel("passo t")
ax.set_ylabel("quanto sobra do sprite")
ax.legend()
fig.tight_layout()
fig.savefig("agendas.png", dpi=300)
