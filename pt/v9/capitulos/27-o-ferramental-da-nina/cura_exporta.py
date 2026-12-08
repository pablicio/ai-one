import csv
from collections import Counter

import numpy as np
import torch

from capivara.ddim import gera_ddim
from capivara.difusao import agenda_cosseno, de_difusao
from capivara.ferramenta import decide, exporta, semente
from capivara.orienta import Orientada
from capivara.paleta import quantiza
from capivara.procedencia import impressao, le
from capivara.sprites import carrega
from capivara.unet_classe import UNetClasse

_, _, paleta = carrega()
with open("marcas.csv", encoding="utf-8") as f:
    marcas = {(m["item"], int(m["posicao"])): m["decisao"]
              for m in csv.DictReader(f)}
linhas = decide("fila", marcas)
estados = Counter(linha["estado"] for linha in linhas)
print(dict(estados))
servem = estados["aprovado"] + estados["ajustar"]
print(f"servem {servem} de {len(linhas)}: "
      f"p = {servem / len(linhas):.2f}")

indice = exporta("fila", linhas, paleta, "editor/itens")
folha, _ = le("editor/itens.png")
print(f"folha {folha.shape}, {len(indice)} sprites no índice")
iguais = all(
    impressao(folha[:, d["x"]:d["x"] + 32].tobytes())
    == d["impressao"] for d in indice.values())
print("a folha devolve cada sprite intacto:", iguais)

# refazer um candidato só com o que o registro guarda
pocao = next(linha for linha in linhas
             if linha["item"] == "poção de cura"
             and linha["posicao"] == "2")
s, k = int(pocao["semente"]), int(pocao["posicao"])
assert s == semente("poção de cura")
rede = UNetClasse()
rede.load_state_dict(torch.load("unet_classe.pt"))
rede.eval()
pedido = Orientada(rede, torch.full((8,), 2), 2.5)
x = gera_ddim(pedido, 8, agenda_cosseno(), 50, s, eta=1.0)
refeito = quantiza(de_difusao(x).numpy(), paleta)[k]
print("refeito pela semente:",
      impressao(refeito.astype(np.uint8).tobytes())
      == pocao["impressao"])
