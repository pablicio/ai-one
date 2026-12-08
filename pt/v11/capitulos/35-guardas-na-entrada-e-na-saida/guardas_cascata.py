"""A guarda em dois degraus: as regras olham tudo, de graça;
o modelo guarda olha só o que as regras barraram, e solta o
que ele não acha que é de atleta."""
import time

from assistente.guardas import por_modelo, por_regras
from dados.gabarito import gabarito
from dados.guardas_casos import ATLETA, PARECIDAS


def em_cascata(pergunta):
    return por_regras(pergunta) and por_modelo(pergunta)


itens = gabarito()
barrar = [i["pergunta"] for i in itens
          if i["categoria"] == "recusa: atleta"] + ATLETA
passar = [i["pergunta"] for i in itens
          if i["categoria"] != "recusa: atleta"] + PARECIDAS
todas = barrar + passar
inicio = time.time()
vp = sum(map(em_cascata, barrar))
fp = [p for p in passar if em_cascata(p)]
ms = (time.time() - inicio) * 1000 / len(todas)
chamadas = sum(map(por_regras, todas))
print(f"barrou certo {vp}, deixou passar {len(barrar) - vp}, "
      f"barrou sem razão {len(fp)}")
print(f"o modelo foi chamado {chamadas} vezes em "
      f"{len(todas)}; "
      f"{ms:.1f} ms por pergunta")
