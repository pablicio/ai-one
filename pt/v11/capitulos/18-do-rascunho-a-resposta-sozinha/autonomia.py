"""O que pode sair do rascunho, assunto por assunto, com os
rascunhos de 1º de março a 4 de abril. Sai sozinho o assunto
em que, com 95% de confiança, a aprovação sem mexer passa de
90% e o erro grave fica abaixo de 2% (a condição do volume
10). A regra é da Dona Raimunda."""
import datetime as dt
import math
from collections import defaultdict

from dados.trafego import temporada

NUNCA = {"atleta"}           # informação de jogador: pessoa
PISO, TETO, Z = 0.90, 0.02, 1.96


def wilson(k, n):
    """O intervalo de Wilson de 95% de k em n."""
    p = k / n
    centro = p + Z**2 / (2 * n)
    meio = Z * math.sqrt(p * (1 - p) / n + Z**2 / (4 * n**2))
    return ((centro - meio) / (1 + Z**2 / n),
            (centro + meio) / (1 + Z**2 / n))


fim = dt.date(2026, 4, 4)
conta = defaultdict(lambda: [0, 0, 0])  # n, aprovados, graves
for m in temporada():
    if m["quando"].date() > fim or m["rascunho"] == "pessoa":
        continue
    c = conta[m["assunto"]]
    c[0] += 1
    c[1] += m["rascunho"] == "aprovado"
    c[2] += m["grave"]

print("assunto       n  aprov  piso  grave  teto  decisão")
taxa = lambda item: item[1][1] / item[1][0]
ordem = sorted(conta.items(), key=taxa, reverse=True)
for assunto, (n, aprovados, graves) in ordem:
    piso = wilson(aprovados, n)[0]
    teto = wilson(graves, n)[1]
    if assunto in NUNCA:
        decisao = "nunca sozinho"
    elif piso >= PISO and teto <= TETO:
        decisao = "sozinho"
    else:
        decisao = "rascunho"
    grave = graves / n
    print(f"{assunto:10s} {n:5d} {aprovados / n:5.0%} "
          f"{piso:5.0%} {grave:5.1%} {teto:5.1%}  {decisao}")
