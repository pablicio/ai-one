import matplotlib.pyplot as plt
import torch
import torch.nn.functional as F

from capivara.ddim import passo_ddim
from capivara.difusao import agenda_cosseno
from capivara.gera import na_paleta
from capivara.pedido_texto import carrega_rede, vocab
from capivara.sprites import carrega, rgba
from capivara.texto import VAZIO, Descrita

_, _, paleta = carrega()
rede = carrega_rede()
alfa_barra = agenda_cosseno()
frases = ["espada de fogo rara"] * 4
frases += ["machado de fogo raro"] * 4
nums = vocab(frases)
pedido = Descrita(rede, nums, vocab([VAZIO] * 8), 5.0)

torch.manual_seed(3)
x = torch.randn(8, 4, 32, 32)
pesos = torch.zeros(8, 256, 6)       # casa x palavra, somados
agenda = torch.linspace(1000, 0, 51).round().long()
agenda = agenda.tolist()
with torch.no_grad():
    for t, t_ant in zip(agenda[:-1], agenda[1:]):
        previsto = pedido(x, torch.full((8,), t))
        pesos += rede.olha_sobe2.pesos[:8]       # com pedido
        x = passo_ddim(x, t, t_ant, previsto, alfa_barra, 1.0)
pesos /= len(agenda) - 1
idx = na_paleta(x, paleta)
# as casas de 16 x 16 que têm algum pixel do item
item = torch.tensor(idx > 0).float()[:, None]
item = F.max_pool2d(item, 2).flatten(1)[..., None]

for k in (0, 4):
    palavras = frases[k].split()
    p, m = pesos[k:k + 4, :, :4], item[k:k + 4]
    dentro = (p * m).sum(1) / m.sum(1)
    fora = (p * (1 - m)).sum(1) / (1 - m).sum(1)
    cabeca = "".join(f"{w:>9s}" for w in palavras)
    print(" " * 14 + cabeca)
    for nome, v in (("dentro", dentro), ("fora", fora)):
        print(f"{nome:14s}" + "".join(f"{q:9.0%}"
                                      for q in v.mean(0)))

fogo = nums == vocab.numero["fogo"]
mapa = (pesos * fogo[:, None].float()).sum(dim=2)
fig, eixos = plt.subplots(2, 8, figsize=(10, 2.8))
for k in range(8):
    eixos[0, k].imshow(rgba(idx, paleta)[k].transpose(1, 2, 0))
    eixos[1, k].imshow(mapa[k].reshape(16, 16), cmap="magma")
    for ax in eixos[:, k]:
        ax.axis("off")
fig.tight_layout()
fig.savefig("mapa_fogo.png", dpi=300)
