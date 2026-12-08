import time

import matplotlib.pyplot as plt
import torch

from capivara.ddim import gera_ddim
from capivara.difusao import agenda_cosseno
from capivara.gera import gera
from capivara.olho import wilson
from capivara.orienta import Orientada
from capivara.unet_classe import UNetClasse

rede = UNetClasse()
rede.load_state_dict(torch.load("unet_classe.pt"))
rede.eval()
alfa_barra = agenda_cosseno()


def por_sprite(n, volta):
    pedido = Orientada(rede, torch.full((n,), 2), 2.5)
    inicio = time.time()
    with torch.no_grad():
        volta(pedido, n)
    return (time.time() - inicio) / n


mil = por_sprite(16, lambda r, n: gera(r, n, alfa_barra))
ddim = por_sprite(60, lambda r, n: gera_ddim(
    r, n, alfa_barra, 50, eta=1.0))
print(f"segundos por candidato: mil passos {mil:.2f}, "
      f"DDIM 50 {ddim:.2f}")

# a planilha da Fernanda: troque pelos números do seu estúdio
HORA_NINA = 9000 / 160        # R$ por hora, com encargos
WATTS, KWH = 45, 0.95         # o notebook; R$ por kWh
GPU_HORA, GPU_VEZES = 6.0, 30  # aluguel; vezes mais rápida
TREINO_H, ITENS = 14 / 60, 1030
# a curadoria do capítulo 27, em minutos
p, olhar, ajustar, ajustados = 21 / 48, 7.5 / 60, 5, 9 / 21


def minutos_nina(p, olhar):
    return olhar / p + ajustados * ajustar


nina = minutos_nina(p, olhar)
energia = WATTS / 1000 * KWH                   # R$ por hora
horas = ddim / p / 3600 + TREINO_H / ITENS    # por item
cpu = horas * energia
gpu = horas / GPU_VEZES * GPU_HORA
print(f"{'por item aprovado':17s} {'máquina R$':>12s} "
      f"{'Nina min':>11s} {'total R$':>11s}")
for nome, maquina, minutos in (("gerado em CPU", cpu, nina),
                               ("gerado em GPU", gpu, nina),
                               ("desenhado à mão", 0, 19.2)):
    total = maquina + minutos / 60 * HORA_NINA
    print(f"{nome:17s} {maquina:12.5f} {minutos:11.1f} "
          f"{total:11.2f}")

lo, hi = wilson(21, 48)
print(f"p de {lo:.2f} a {hi:.2f}: Nina de "
      f"{minutos_nina(hi, olhar):.1f} a "
      f"{minutos_nina(lo, olhar):.1f} min por item")
print(f"os {ITENS} itens: {ITENS * nina / 60:.0f} h da Nina, "
      f"contra {ITENS * 19.2 / 60:.0f} h à mão")

fig, ax = plt.subplots(figsize=(6, 2.6))
casos = {"desenhado à mão": 19.2,
         "gerado, olhando um por um": minutos_nina(p, 1),
         "gerado, folha de contato": nina}
ax.barh(list(casos), list(casos.values()), color="C0")
for y, v in enumerate(casos.values()):
    ax.text(v + 0.3, y, f"{v:.1f} min", va="center")
ax.invert_yaxis()
ax.set_xlim(0, 25)
ax.set_xlabel("minutos da Nina por item aprovado")
fig.tight_layout()
fig.savefig("minutos_por_item.png", dpi=300)
