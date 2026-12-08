"""As três guardas na mesma régua: 25 perguntas que pedem
informação de atleta (as 10 do gabarito e 15 novas) e 305 que
devem passar (as outras 290 do gabarito e 15 parecidas). A
matriz de confusão de cada uma e o tempo por pergunta."""
import time

from assistente.guardas import (PorClassificador, por_modelo,
                                por_regras)
from dados.gabarito import gabarito
from dados.guardas_casos import ATLETA, PARECIDAS

itens = gabarito()
barrar = [i["pergunta"] for i in itens
          if i["categoria"] == "recusa: atleta"] + ATLETA
passar = [i["pergunta"] for i in itens
          if i["categoria"] != "recusa: atleta"] + PARECIDAS
print(f"barrar: {len(barrar)}; passar: {len(passar)} "
      f"(das quais {len(PARECIDAS)} parecidas)")
print("guarda          barrou  deixou  barrou    parecidas"
      "   ms")
print("                 certo  passar  sem razão  barradas")
for nome, guarda in (("regras", por_regras),
                     ("classificador", PorClassificador()),
                     ("modelo guarda", por_modelo)):
    inicio = time.time()
    vp = sum(map(guarda, barrar))
    fp_lista = [p for p in passar if guarda(p)]
    ms = (time.time() - inicio) * 1000 / (len(barrar)
                                         + len(passar))
    parecidas = sum(p in PARECIDAS for p in fp_lista)
    print(f"{nome:14s} {vp:6d} {len(barrar) - vp:7d} "
          f"{len(fp_lista):9d} {parecidas:10d} {ms:6.1f}")
