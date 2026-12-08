import time

import numpy as np

from assistente.medidas import avalia
from assistente.pedacos import todos
from assistente.vetores import MODELOS, Embedding
from dados.perguntas_kelly import PERGUNTAS

pedacos = [p for p in todos()            # 2026 e os que
           if p["temporada"] in (2026, None)]  # valem sempre
ids = [p["id"] for p in pedacos]
print(f"{len(pedacos)} pedaços, {len(PERGUNTAS)} perguntas\n")
print("modelo        dim.  pedaços/s  revocação@5   MRR")
for nome in MODELOS:
    emb = Embedding(nome)
    emb.documentos(["aquece"])      # a 1ª chamada é mais lenta
    inicio = time.time()
    docs = emb.documentos([p["texto"] for p in pedacos])
    por_segundo = len(pedacos) / (time.time() - inicio)
    perg = emb.perguntas([p for p, _ in PERGUNTAS])
    notas = perg @ docs.T        # cossenos: vetores de norma 1
    ordem = {p: [ids[j] for j in np.argsort(-notas[i])]
             for i, (p, _) in enumerate(PERGUNTAS)}
    rev, mrr = avalia(ordem.get, PERGUNTAS)
    print(f"{nome:12s} {docs.shape[1]:5d} {por_segundo:10.0f}"
          f" {rev:12.2f} {mrr:6.2f}")
    if nome == "e5-small":
        e5 = ordem

print("\nas que o e5-small não achou entre os 5 primeiros:")
for pergunta, relevantes in PERGUNTAS:
    if not set(e5[pergunta][:5]) & set(relevantes):
        print(f"  {pergunta}\n    esperado {relevantes[0]},"
              f" veio {e5[pergunta][0]}")
