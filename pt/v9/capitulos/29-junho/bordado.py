import matplotlib.pyplot as plt
import numpy as np
import torch

from capivara.completa import refina
from capivara.difusao import agenda_cosseno, para_difusao
from capivara.gera import na_paleta
from capivara.orienta import Orientada
from capivara.sprites import carrega, cores_rgba, rgba
from capivara.unet_classe import UNetClasse

# o gráfico da Dona Iolanda: um símbolo por ponto
GRAFICO = """
  XXXXXXXXXXXXXXXX
 XooooooooooooooooX
 XovvvvvvvXaaaaaaoX
 XovvvvvvvXaaaaaaoX
 XovvvvvvvXaaaaaaoX
 XovvvvvvvXaaaaaaoX
 XovvvvvvXXXaaaaaoX
 XoXXXXXXXoXXXXXXoX
 XoaaaaaaXXXvvvvvoX
 XoaaaaaaaXvvvvvvoX
  XoaaaaaaXvvvvvoX
  XoaaaaaaXvvvvvoX
   XoaaaaaXvvvvoX
    XoaaaaXvvvoX
     XooaaXvvoX
      XXooooXX
        XXXX
"""
LEGENDA = {" ": 0, "X": 1, "o": 6, "a": 7, "v": 12}

linhas = GRAFICO.strip("\n").split("\n")
desenho = np.zeros((32, 32), np.int64)
for y, linha in enumerate(linhas):
    for x, ponto in enumerate(linha):
        desenho[7 + y, 6 + x] = LEGENDA[ponto]

_, _, paleta = carrega()
rede = UNetClasse()
rede.load_state_dict(torch.load("unet_classe.pt"))
rede.eval()
x0 = para_difusao(torch.tensor(rgba(desenho[None], paleta)))
x0 = x0.repeat(4, 1, 1, 1)
escudo = Orientada(rede, torch.full((4,), 3), 2.0)
resultados = {}
vermelho = np.isin(desenho, (11, 12)).sum()
print(f"pontos vermelhos no bordado: {vermelho}")
for t0 in (300, 500):
    torch.manual_seed(t0)
    x = refina(escudo, x0, t0, agenda_cosseno())
    resultados[t0] = na_paleta(x, paleta)
    sobram = np.isin(resultados[t0], (11, 12)).sum(axis=(1, 2))
    print(f"passo {t0}: sobram {sobram} vermelhos")

cores = cores_rgba(paleta)
fig, eixos = plt.subplots(2, 5, figsize=(7, 3))
for ax in eixos.ravel():
    ax.set_xticks([])
    ax.set_yticks([])
eixos[0, 0].imshow(cores[desenho], interpolation="nearest")
eixos[0, 0].set_title("o bordado", fontsize=9)
eixos[1, 0].axis("off")
for linha, t0 in enumerate(resultados):
    for k in range(4):
        eixos[linha, k + 1].imshow(cores[resultados[t0][k]],
                                   interpolation="nearest")
    eixos[linha, 1].set_title(f"passo {t0}", fontsize=9,
                              loc="left")
fig.tight_layout()
fig.savefig("bordado.png", dpi=300)
