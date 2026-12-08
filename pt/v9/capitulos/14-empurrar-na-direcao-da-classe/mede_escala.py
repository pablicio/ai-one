import torch

from capivara.avalia import treina_classificador
from capivara.ddim import gera_ddim
from capivara.difusao import agenda_cosseno
from capivara.gera import na_paleta
from capivara.orienta import Orientada
from capivara.paleta import soltos
from capivara.sprites import carrega, rgba
from capivara.unet_classe import UNetClasse

indices, classes, paleta = carrega()
img = torch.tensor(rgba(indices, paleta))
y = torch.tensor(classes)
classificador = treina_classificador(img, y)
rede = UNetClasse()
rede.load_state_dict(torch.load("unet_classe.pt"))
pedidos = torch.arange(6).repeat_interleave(16)


def variedade(idx):
    """Fração média de pixels diferentes entre dois sprites
    da mesma classe pedida."""
    t = torch.tensor(idx).flatten(1)
    fracoes = []
    for c in range(6):
        g = t[pedidos == c]
        dif = (g[:, None] != g[None]).float().mean(dim=2)
        fracoes.append(dif.sum() / (len(g) * (len(g) - 1)))
    return torch.stack(fracoes).mean()


print("escala  atendidos  variedade  soltos")
for escala in (1, 2, 3, 5, 8):
    x = gera_ddim(Orientada(rede, pedidos, escala), 96,
                  agenda_cosseno(), 50, semente=9, eta=1.0)
    idx = na_paleta(x, paleta)
    vistos = classificador(torch.tensor(rgba(idx, paleta)))
    certos = (vistos.argmax(1) == pedidos).float().mean()
    v, s = variedade(idx), soltos(idx)
    print(f"{escala:6d} {certos:10.0%} {v:10.1%} {s:7.2%}")
