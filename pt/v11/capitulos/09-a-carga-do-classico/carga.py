"""A terça da venda do segundo clássico, 16 de março, numa
fila com o servidor do clube: as mensagens chegam como no
apêndice A4, o cache exato responde as repetidas, e o resto
espera a vez no modelo. Os tempos de cada rota são sorteados
entre os cem medidos no capítulo 3."""
import datetime as dt
import json
import math
import random
from collections import defaultdict

from assistente.cache import normaliza, pessoal
from dados.trafego import do_dia

GANHO = 1.25        # as quatro vagas: 25% mais vazão (cap. 8)
with open("tempos.json", encoding="utf-8") as f:
    medidos = json.load(f)
por_rota = defaultdict(list)
for t in medidos:
    por_rota[t["rota"]].append(t["total"] / GANHO)


def simula(mensagens, modo_classico=None, semente=16):
    """Para cada mensagem, quanto ela esperou até o rascunho
    ficar pronto (segundos) e se usou o modelo."""
    rng = random.Random(semente)
    livre, guardadas, saida = 0.0, {}, []
    for m in mensagens:
        chegou = m["quando"].timestamp()
        chave = normaliza(m["texto"])
        cabe = m["rota"] == "fixo" and not pessoal(m["texto"])
        idade = chegou - guardadas.get(chave, -1e9)
        if cabe and 0 <= idade < 6 * 3600:
            saida.append((0.0, False))   # o cache, na hora
            continue
        inicio = max(chegou, livre)
        if (modo_classico and m["rota"] == "agente"
                and inicio - chegou > modo_classico):
            saida.append((0.0, False))   # recebimento + pessoa
            continue
        livre = inicio + rng.choice(por_rota[m["rota"]])
        saida.append((livre - chegou, True))
        if cabe:
            guardadas[chave] = livre
    return saida


def p(lista, q):
    """O percentil pela posição mais próxima (capítulo 3)."""
    ordem = sorted(lista)
    return ordem[max(math.ceil(q / 100 * len(ordem)) - 1, 0)]


media = sum(sum(v) for v in por_rota.values()) / len(medidos)
print(f"capacidade do modelo: {60 / media:.1f} rascunhos/min")
dia = do_dia(dt.date(2026, 3, 16))
for nome, modo in [("como está", None),
                   ("modo clássico", 10 * 60)]:
    saida = simula(dia, modo)
    hora, modelo = defaultdict(list), defaultdict(int)
    for m, (e, usou) in zip(dia, saida):
        hora[m["quando"].hour].append(e / 60)
        modelo[m["quando"].hour] += usou
    print(f"\n{nome}, espera até o rascunho (minutos):")
    print("hora  chegaram  modelo  mediana    p90   pior")
    for h in (8, 10, 11, 12, 14, 16, 19, 21):
        e = hora[h]
        print(f"{h:3d}h {len(e):9d} {modelo[h]:7d} "
              f"{p(e, 50):8.0f} {p(e, 90):6.0f} "
              f"{max(e):6.0f}")
