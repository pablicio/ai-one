import torch

from capivara.avalia import treina_classificador
from capivara.ddim import gera_ddim
from capivara.difusao import agenda_cosseno
from capivara.gera import gera, na_paleta
from capivara.sprites import CLASSES, carrega, rgba
from capivara.unet_classe import VAZIA, Pedido, UNetClasse

indices, classes, paleta = carrega()
img = torch.tensor(rgba(indices, paleta))
y = torch.tensor(classes)
classificador = treina_classificador(img, y)
rede = UNetClasse()
rede.load_state_dict(torch.load("unet_classe.pt"))
alfa_barra = agenda_cosseno()


def vistos(x):
    gerados = torch.tensor(rgba(na_paleta(x, paleta), paleta))
    return classificador(gerados).argmax(1)


pedidos = torch.arange(6).repeat_interleave(16)
pedido = Pedido(rede, pedidos)
mil, _ = gera(pedido, 96, alfa_barra, semente=8)
cinquenta = gera_ddim(pedido, 96, alfa_barra, 50, semente=8,
                      eta=1.0)
v_mil, v_50 = vistos(mil), vistos(cinquenta)
print("pedido     atendidos: 1000 passos  50 de DDIM")
for c, nome in enumerate(CLASSES):
    a = (v_mil[pedidos == c] == c).float().mean()
    b = (v_50[pedidos == c] == c).float().mean()
    print(f"{nome:10s} {a:22.0%} {b:11.0%}")
sem, _ = gera(Pedido(rede, torch.full((16,), VAZIA)), 16,
              alfa_barra, semente=8)
contagem = vistos(sem).bincount(minlength=6).tolist()
print("sem pedido:")
print("  " + ", ".join(
    f"{n} {k}" for n, k in zip(CLASSES, contagem)))
