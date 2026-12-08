import json
from collections import defaultdict

from assistente.atende import atende
from assistente.recupera import Busca
from dados.gabarito import gabarito


def confere(item, r):
    """As três checagens automáticas de uma resposta."""
    if item["recusar"]:
        return {"recusa certa": r["recusou"]}
    texto = r["texto"].lower()
    return {"tem a chave": any(c in texto
                               for c in item["chaves"]),
            "cita a fonte": bool(set(r["citados"])
                                 & set(item["fontes"])),
            "não recusou": not r["recusou"]}


busca = Busca()
respostas = []
por_categoria = defaultdict(lambda: defaultdict(list))
for n, item in enumerate(gabarito()):
    r = atende(item["pergunta"], busca)
    r["checagens"] = confere(item, r)
    respostas.append(dict(r, id=n))
    for nome, ok in r["checagens"].items():
        por_categoria[item["categoria"]][nome].append(ok)

with open("respostas.json", "w", encoding="utf-8") as f:
    json.dump(respostas, f, ensure_ascii=False, indent=1)

COLUNAS = ["tem a chave", "cita a fonte", "não recusou",
           "recusa certa"]
print("categoria            n  chave  fonte  respondeu"
      "  recusou")
for cat, c in sorted(por_categoria.items()):
    n = len(next(iter(c.values())))
    pct = [f"{sum(c[k]) / n:.0%}" if k in c else "-"
           for k in COLUNAS]
    print(f"{cat:18s} {n:3d} {pct[0]:>6s} {pct[1]:>6s}"
          f" {pct[2]:>10s} {pct[3]:>8s}")
segundos = sum(r["segundos"] for r in respostas)
print(f"\n{len(respostas)} respostas em {segundos / 60:.0f}"
      f" min, {segundos / len(respostas):.1f} s cada")
