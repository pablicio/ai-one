import time

from assistente.medidas import avalia
from assistente.recupera import Busca
from dados.perguntas_kelly import PERGUNTAS

busca = Busca()
busca.vetor("aquece")           # a 1ª consulta é mais lenta
metodos = {"palavra (BM25)": busca.palavra,
           "vetor (e5-small)": busca.vetor,
           "híbrida (RRF)": busca.hibrida,
           "híbrida + reordenação": busca.reordena}
print("método                 revocação@5    MRR"
      "  ms/pergunta")
for nome, metodo in metodos.items():
    inicio = time.time()
    rev, mrr = avalia(metodo, PERGUNTAS)
    ms = (time.time() - inicio) / len(PERGUNTAS) * 1000
    print(f"{nome:22s} {rev:12.2f} {mrr:6.2f} {ms:12.0f}")

for pergunta in ["qual setor é o B2?",
                 "o moleque entra comigo?"]:
    print(f"\n{pergunta}")
    for nome in ("palavra (BM25)", "vetor (e5-small)"):
        tres = [i.replace("regulamento-2026-", "")
                for i in metodos[nome](pergunta)[:3]]
        print(f"  {nome:17s}", ", ".join(tres))
