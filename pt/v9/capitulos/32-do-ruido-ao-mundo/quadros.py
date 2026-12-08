import matplotlib.pyplot as plt
import numpy as np
import torch

from capivara.completa import refina
from capivara.ddim import gera_ddim, passo_ddim
from capivara.difusao import agenda_cosseno, para_difusao, pula
from capivara.gera import na_paleta
from capivara.memoria import parecido
from capivara.orienta import Orientada
from capivara.sprites import carrega, cores_rgba, rgba
from capivara.unet_classe import UNetClasse

_, _, paleta = carrega()
rede = UNetClasse()
rede.load_state_dict(torch.load("unet_classe.pt"))
rede.eval()
alfa_barra = agenda_cosseno()
bolsa = Orientada(rede, torch.full((4,), 5), 2.0)
ALTURAS = [0, 4, 8, 4]     # o pulo: chão, sobe, topo, desce


def volta_compartilhada(x0, t0, ruido):
    """A volta do DDIM sem sorteio (eta 0), partindo de um
    ruído escolhido, e não sorteado."""
    x = pula(x0, t0, alfa_barra, ruido)
    agenda = torch.linspace(t0, 0, 51).round().long().tolist()
    for t, t_ant in zip(agenda[:-1], agenda[1:]):
        previsto = bolsa(x, torch.full((4,), t))
        x = passo_ddim(x, t, t_ant, previsto, alfa_barra, 0.0)
    return na_paleta(x, paleta)


def coerencia(quadros):
    """Cada quadro, descido de volta, contra o primeiro."""
    pares = zip(quadros[1:], ALTURAS[1:])
    return np.array([parecido(np.roll(q, d, axis=0),
                              quadros[0][None])[0]
                     for q, d in pares])


with torch.no_grad():
    # o quadro base: a 1ª de oito bolsas com folga em cima
    candidatas = na_paleta(gera_ddim(Orientada(
        rede, torch.full((8,), 5), 2.0), 8, alfa_barra, 50,
        semente=3, eta=1.0), paleta)
    base = next(c for c in candidatas
                if np.where(c > 0)[0].min() >= 8)
    ideal = np.stack([np.roll(base, -d, axis=0)
                      for d in ALTURAS])
    x0 = para_difusao(torch.tensor(rgba(ideal, paleta)))

    jeitos = {"ideal": ideal}
    x = gera_ddim(bolsa, 4, alfa_barra, 50, semente=7, eta=1.0)
    jeitos["independentes"] = na_paleta(x, paleta)
    torch.manual_seed(30)
    jeitos["refinados"] = na_paleta(
        refina(bolsa, x0, 300, alfa_barra), paleta)
    torch.manual_seed(30)
    ruido = torch.randn(1, 4, 32, 32)
    andando = torch.cat([torch.roll(ruido, -d, dims=2)
                         for d in ALTURAS])
    jeitos["ruído junto"] = volta_compartilhada(x0, 300,
                                                andando)

print("jeito           quadro 2  quadro 3  quadro 4")
for nome, quadros in list(jeitos.items())[1:]:
    c = coerencia(quadros)
    print(f"{nome:14s}" + "".join(f"{v:10.0%}" for v in c))

cores = cores_rgba(paleta)
fig, eixos = plt.subplots(4, 4, figsize=(5, 5.4))
for linha, (nome, quadros) in enumerate(jeitos.items()):
    for k in range(4):
        ax = eixos[linha, k]
        ax.imshow(cores[quadros[k]], interpolation="nearest")
        ax.set_xticks([])
        ax.set_yticks([])
    eixos[linha, 0].set_ylabel(nome, fontsize=8)
fig.tight_layout()
fig.savefig("quadros.png", dpi=300)
