import time

import matplotlib.pyplot as plt
import torch
import torch.nn.functional as F

from capivara.avalia import frechet, treina_classificador
from capivara.estavel import Media, com_espectral, perda_d
from capivara.estilo import ANDARES, GeradorEstilo
from capivara.gan import Discriminador
from capivara.sprites import carrega, rgba

indices, classes, paleta = carrega()
x = torch.tensor(rgba(indices, paleta))
classificador = treina_classificador(x, torch.tensor(classes))
real = classificador.caracteristicas(x[:1300])


def mede(G):
    G.eval()
    torch.manual_seed(99)
    with torch.no_grad():
        falsos = G(torch.randn(512, G.d))
    G.train()
    return frechet(real, classificador.caracteristicas(falsos))


def treina(espectral=False, gama=0.0, media=False, epocas=40):
    torch.manual_seed(0)
    G, D = GeradorEstilo(), Discriminador()
    if espectral:
        D = com_espectral(D)
    calma = Media(G) if media else None
    betas = (0.5, 0.999)
    opt_g = torch.optim.Adam(G.parameters(), 2e-4, betas=betas)
    opt_d = torch.optim.Adam(D.parameters(), 2e-4, betas=betas)
    curva = []
    for epoca in range(1, epocas + 1):
        ordem = torch.randperm(len(x))
        for i in range(0, len(x) - 63, 64):
            real_lote = x[ordem[i:i + 64]]
            falso = G(torch.randn(64, G.d))
            perda = perda_d(D, real_lote, falso.detach(), gama)
            opt_d.zero_grad()
            perda.backward()
            opt_d.step()
            bce = F.binary_cross_entropy_with_logits
            perda_g = bce(D(falso), torch.ones(64))
            opt_g.zero_grad()
            perda_g.backward()
            opt_g.step()
            if calma:
                calma.atualiza(G)
        if epoca % 5 == 0:
            curva.append(mede(calma.G if calma else G))
    return curva


variantes = {"sem nada": {}, "espectral": {"espectral": True},
             "R1": {"gama": 1.0},
             "média": {"media": True},
             "as três": {"espectral": True, "gama": 1.0,
                         "media": True}}
inicio = time.time()
curvas = {nome: treina(**op) for nome, op in variantes.items()}
print("época" + "".join(f"{n:>10s}" for n in curvas))
for k, epoca in enumerate(range(5, 41, 5)):
    print(f"{epoca:5d}" + "".join(f"{c[k]:10.0f}"
                                  for c in curvas.values()))
print(f"cinco treinos: {(time.time() - inicio) / 60:.0f} min")

fig, ax = plt.subplots(figsize=(6, 3.2))
for nome, c in curvas.items():
    ax.plot(range(5, 41, 5), c, marker="o", label=nome)
ax.set_xlabel("época")
ax.set_ylabel("Fréchet")
ax.set_yscale("log")
ax.legend(fontsize=7)
fig.tight_layout()
fig.savefig("estabilidade.png", dpi=300)
