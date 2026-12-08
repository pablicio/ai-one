import csv
import time

import matplotlib.pyplot as plt
import torch

from capivara.ferramenta import le_registro, produz
from capivara.procedencia import impressao, le
from capivara.sprites import carrega, cores_rgba
from capivara.unet_classe import UNetClasse

nina, _, paleta = carrega()
rede = UNetClasse()
rede.load_state_dict(torch.load("unet_classe.pt"))
rede.eval()
pesos = impressao(open("unet_classe.pt", "rb").read())
with open("planilha.csv", encoding="utf-8") as f:
    planilha = list(csv.DictReader(f))

inicio = time.time()
produz(rede, planilha, nina, paleta, "fila", pesos)
linhas = le_registro("fila")
segundos = time.time() - inicio
print(f"{len(linhas)} candidatos em {segundos:.0f} s")
for estado in ("na fila", "bloqueado"):
    quantos = sum(lin["estado"] == estado for lin in linhas)
    print(f"  {estado}: {quantos}")

# a folha de contato: uma fileira por item, numerada
cores = cores_rgba(paleta)
fig, eixos = plt.subplots(len(planilha), 8,
                         figsize=(8, 6.4))
for linha in linhas:
    i = [p["item"] for p in planilha].index(linha["item"])
    k = int(linha["posicao"])
    sprite, _ = le(f"fila/{linha['impressao']}.png")
    ax = eixos[i, k]
    ax.imshow(cores[sprite], interpolation="nearest")
    if linha["estado"] == "bloqueado":
        ax.plot([0, 31], [0, 31], color="C3")
        ax.plot([0, 31], [31, 0], color="C3")
    ax.set_xticks([])
    ax.set_yticks([])
    if i == 0:
        ax.set_title(str(k), fontsize=9)
    if k == 0:
        ax.set_ylabel(linha["item"], fontsize=7, rotation=0,
                      ha="right", va="center")
fig.tight_layout()
fig.savefig("contato.png", dpi=300)
