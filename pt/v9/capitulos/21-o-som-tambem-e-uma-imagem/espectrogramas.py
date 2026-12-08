import matplotlib.pyplot as plt
import torch

from capivara.som import (PASSO, TAXA, decibeis, espectrograma,
                          filtros_mel)
from dados.gerar_sons import sons

ondas, tipos = sons()
escolhidos = {"moeda": ondas[0], "pulo": ondas[200]}
mel = filtros_mel()
fig, eixos = plt.subplots(3, 2, figsize=(7, 6))
for k, (nome, onda) in enumerate(escolhidos.items()):
    tempo = torch.arange(len(onda)) / TAXA
    eixos[0, k].plot(tempo, onda, linewidth=0.3)
    eixos[0, k].set_title(nome)
    modulo = espectrograma(torch.tensor(onda))
    fim = modulo.shape[1] * PASSO / TAXA
    caixa = (0, fim, 0, TAXA / 2)
    eixos[1, k].imshow(decibeis(modulo), origin="lower",
                       aspect="auto", extent=caixa)
    eixos[2, k].imshow(decibeis(mel @ modulo), origin="lower",
                       aspect="auto", extent=(0, fim, 0, 64))
eixos[0, 0].set_ylabel("onda")
eixos[1, 0].set_ylabel("Hz")
eixos[2, 0].set_ylabel("faixa mel")
for ax in eixos[2]:
    ax.set_xlabel("segundos")
fig.tight_layout()
fig.savefig("espectrogramas.png", dpi=300)
print(f"{len(ondas)} sons de {ondas.shape[1] / TAXA:.3f} s")
print(f"espectrograma: {tuple(modulo.shape)}, "
      f"mel: {tuple((mel @ modulo).shape)}")
