import torch

from capivara.avalia import treina_classificador
from capivara.difusao import agenda_cosseno, de_difusao
from capivara.gera import gera, na_paleta
from capivara.paleta import fora_da_paleta, soltos
from capivara.paleta import meio_transparentes
from capivara.sprites import carrega, rgba
from capivara.unet import UNet

indices, classes, paleta = carrega()
img = torch.tensor(rgba(indices, paleta))
y = torch.tensor(classes)
classificador = treina_classificador(img, y)
unet = UNet()
unet.load_state_dict(torch.load("unet.pt"))
x, _ = gera(unet, 64, agenda_cosseno(), semente=9)


def ficha(nome, crus, idx, sem_si=False):
    """Uma linha da tabela: os critérios da Nina."""
    fora = fora_da_paleta(crus, paleta)
    meio = meio_transparentes(crus)
    pred = classificador(torch.tensor(rgba(idx, paleta)))
    fatia = pred.argmax(1).bincount(minlength=6) / len(idx)
    iguais = (idx[:, None] == indices[None]).mean(axis=(2, 3))
    if sem_si:                        # cada um é igual a si
        iguais[iguais == 1] = 0
    copias = (iguais == 1).any(axis=1).sum()
    solto = soltos(idx)
    print(f"{nome:8s} {fora:5.1%} {meio:5.1%} {solto:6.2%}"
          f" {fatia.min().item():7.1%} {copias:6d}"
          f" {iguais.max(axis=1).mean():8.0%}")


print(f"{'':8s} {'fora':>5s} {'meio':>5s} {'soltos':>6s}"
      f" {'menor':>7s} {'cópias':>6s} {'parecido':>8s}")
nina = indices[:64]
ficha("Nina", rgba(nina, paleta), nina, sem_si=True)
ficha("difusão", de_difusao(x).numpy(), na_paleta(x, paleta))
