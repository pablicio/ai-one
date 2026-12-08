import matplotlib.pyplot as plt
import torch

from capivara.avalia import treina_classificador
from capivara.difusao import (agenda_cosseno, agenda_linear,
                              de_difusao, para_difusao, pula)
from capivara.sprites import carrega, rgba

indices, classes, paleta = carrega()
img = torch.tensor(rgba(indices, paleta))
y = torch.tensor(classes)
rede = treina_classificador(img, y)
x0 = para_difusao(img)
passos = list(range(0, 1001, 50))
torch.manual_seed(2)
print("passo   acerto: linear  cosseno")
curvas = {}
for nome, agenda in (("linear", agenda_linear()),
                     ("cosseno", agenda_cosseno())):
    curvas[nome] = []
    for t in passos:
        ruidoso = de_difusao(pula(x0, t, agenda))
        with torch.no_grad():
            certo = (rede(ruidoso).argmax(1) == y).float()
        curvas[nome].append(certo.mean().item())
for i, t in enumerate(passos):
    if t % 250 == 0 or t == 100:
        print(f"{t:5d} {curvas['linear'][i]:15.0%} "
              f"{curvas['cosseno'][i]:8.0%}")

fig, ax = plt.subplots(figsize=(6, 3))
ax.plot(passos, curvas["linear"], label="linear")
ax.plot(passos, curvas["cosseno"], "--", label="cosseno")
ax.axhline(1 / 6, color="gray", linewidth=0.8)
ax.set_xlabel("passo t")
ax.set_ylabel("acerto do classificador")
ax.legend()
fig.tight_layout()
fig.savefig("reconhece.png", dpi=300)
