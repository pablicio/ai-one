import re
from collections import Counter

from dados.mensagens import mensagens
from dados.treino_rotas import GIRIA, treino


def palavras(texto):
    return set(re.findall(r"\w+", texto.lower()))


def jaccard(a, b):
    return len(a & b) / len(a | b)


lote, teste = treino(), mensagens()
print(f"treino: {len(lote)} mensagens; teste: {len(teste)}")
print("rotas no treino:", dict(Counter(r for _, r in lote)))
print("rotas no teste: ",
      dict(Counter(m["rota"] for m in teste)))

# 1. nada do treino pode ser quase igual a uma do teste
pior, par = 0.0, None
for texto, _ in lote:
    for m in teste:
        j = jaccard(palavras(texto), palavras(m["texto"]))
        if j > pior:
            pior, par = j, (texto, m["texto"])
print(f"\nmaior semelhança treino-teste: {pior:.2f}")
print(f"  treino: {par[0]}")
print(f"  teste:  {par[1]}")

# 2. nada repetido dentro do treino
textos = [t.lower() for t, _ in lote]
print(f"repetidas no treino: {len(textos) - len(set(textos))}")

# 3. o jeito da torcida: gíria e áudio transcrito
com = sum(bool(GIRIA.search(t)) for t, _ in lote)
print(f"com gíria ou áudio no treino: {com}/{len(lote)}")
com = sum(bool(GIRIA.search(m["texto"])) for m in teste)
print(f"com gíria ou áudio no teste:  {com}/{len(teste)}")
