"""O portão rápido do pipeline: uma pergunta de cada fato do
gabarito, respondida com a instrução do ar e com a proposta,
num modelo pequeno. Reprova (saída 1) se a proposta perder
duas respostas certas numa categoria, ou três no total.
uso: python portao_gabarito.py no_ar.txt proposta.txt"""
import os
import sys
from collections import defaultdict

# o modelo pequeno, num servidor à parte (no pipeline, um
# contêiner do llama.cpp; aqui, o serviço "pequeno")
os.environ.setdefault("LLM_URL", "http://pequeno:8092/v1")
from assistente.atende import atende          # noqa: E402
from assistente.recupera import Busca         # noqa: E402
from dados.gabarito import gabarito           # noqa: E402

POR_CATEGORIA, NO_TOTAL = 2, 3


def certa(item, r):
    if item["recusar"]:
        return r["recusou"]
    texto = r["texto"].lower()
    return (not r["recusou"]
            and any(c in texto for c in item["chaves"]))


itens = gabarito()[::2]           # um texto por pergunta
itens = [i for n, i in enumerate(itens)  # uma por fato
         if i["recusar"] or n % 2 == 0]
instrucoes = [open(a, encoding="utf-8").read()
              for a in sys.argv[1:3]]           # ar, proposta
busca = Busca()
placar = defaultdict(lambda: [0, 0])     # ar, proposta
perdidas = []
for item in itens:
    no_ar, nova = (certa(item, atende(item["pergunta"], busca,
                                      sistema=i))
                   for i in instrucoes)
    placar[item["categoria"]][0] += no_ar
    placar[item["categoria"]][1] += nova
    if no_ar and not nova:
        perdidas.append(item["pergunta"])

print(f"{len(itens)} perguntas, uma por fato do gabarito")
print("categoria          no ar  proposta")
reprova = False
for cat, (a, b) in sorted(placar.items()):
    marca = "  <- perdeu" if a - b >= POR_CATEGORIA else ""
    reprova |= a - b >= POR_CATEGORIA
    print(f"{cat:18s} {a:5d} {b:9d}{marca}")
total_ar = sum(a for a, _ in placar.values())
total_nova = sum(b for _, b in placar.values())
reprova |= total_ar - total_nova >= NO_TOTAL
print(f"{'total':18s} {total_ar:5d} {total_nova:9d}")
for p in perdidas:
    print(f"  perdida: {p[:50]}")
print("REPROVADA" if reprova else "aprovada")
sys.exit(1 if reprova else 0)
