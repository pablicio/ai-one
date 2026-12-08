"""Na temporada toda: quantas mensagens chegam de um celular
cadastrado, e quantos pedidos pessoais (os que vão para o
agente) chegam de um celular sem cadastro."""
from collections import Counter

from assistente.identidade import donos
from dados.trafego import temporada

conta = Counter()
for m in temporada():
    cadastrado = m["telefone"] in donos()
    conta["mensagens", cadastrado] += 1
    if m["rota"] == "agente":
        conta["pessoais", cadastrado] += 1

for tipo in ("mensagens", "pessoais"):
    sim, nao = conta[tipo, True], conta[tipo, False]
    print(f"{tipo:9s} {sim + nao:6d}; de celular cadastrado "
          f"{sim:6d} ({sim / (sim + nao):.0%})")
