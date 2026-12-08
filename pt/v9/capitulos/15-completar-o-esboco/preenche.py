import numpy as np
import torch

from capivara.completa import completa
from capivara.difusao import agenda_cosseno, para_difusao
from capivara.gera import na_paleta
from capivara.orienta import Orientada
from capivara.sprites import carrega, grade, rgba
from capivara.unet_classe import UNetClasse

indices, classes, paleta = carrega()
rede = UNetClasse()
rede.load_state_dict(torch.load("unet_classe.pt"))
escudo = indices[2413]                # um escudo de ouro raro
guarda = torch.ones(1, 1, 32, 32)
guarda[..., 10:22, 11:21] = 0         # apaga o brasão
apagado = escudo * guarda[0, 0].numpy().astype(int)

x0 = para_difusao(torch.tensor(rgba(escudo[None], paleta)))
x0 = x0.repeat(6, 1, 1, 1)
torch.manual_seed(5)
pedido = Orientada(rede, torch.full((6,), 3), 2.0)
x = completa(pedido, x0, guarda, agenda_cosseno())
novos = na_paleta(x, paleta)
fora = (novos != escudo)[:, guarda[0, 0] == 1].mean()
print(f"pixels guardados que mudaram: {fora:.1%}")
dentro = (novos != escudo)[:, guarda[0, 0] == 0].mean()
print(f"pixels apagados diferentes do original: {dentro:.0%}")
todas = np.concatenate([escudo[None], apagado[None], novos])
grade(rgba(todas, paleta), "preenche.png")
