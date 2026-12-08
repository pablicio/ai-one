"""O índice de estabilidade da população (PSI) dos assuntos,
dia a dia, de 1º a 14 de abril, contra as duas semanas depois
do gabarito novo (22/3 a 4/4); e o gráfico, com as faixas de
atenção e de mudança."""
import datetime as dt
import math
from collections import Counter

import matplotlib.pyplot as plt

from dados.trafego import INICIO, temporada

ATENCAO, MUDANCA, PISO = 0.10, 0.25, 0.0001


def proporcoes(mensagens, assuntos):
    conta = Counter(m["assunto"] for m in mensagens)
    n = len(mensagens)
    return {a: max(conta[a] / n, PISO) for a in assuntos}


def psi(esperada, atual):
    """A soma, por assunto, de (atual - esperada) vezes o log
    da razão entre as duas."""
    return sum((atual[a] - esperada[a])
               * math.log(atual[a] / esperada[a])
               for a in esperada)


msgs = temporada()
assuntos = sorted({m["assunto"] for m in msgs})
semana = lambda m: (m["quando"].date() - INICIO).days // 7
referencia = [m for m in msgs if semana(m) in (3, 4)]
esperada = proporcoes(referencia, assuntos)

print("dia     msgs   PSI  maior mudança")
dias, valores = [], []
for d in range(14):
    dia = dt.date(2026, 4, 1) + dt.timedelta(days=d)
    atuais = [m for m in msgs if m["quando"].date() == dia]
    atual = proporcoes(atuais, assuntos)
    valor = psi(esperada, atual)
    termo = lambda a: ((atual[a] - esperada[a])
                       * math.log(atual[a] / esperada[a]))
    maior = max(assuntos, key=termo)
    sinal = ("  MUDANÇA" if valor >= MUDANCA else
             "  atenção" if valor >= ATENCAO else "")
    print(f"{dia:%d/%m} {len(atuais):6d} {valor:5.2f}  "
          f"{maior} ({esperada[maior]:.1%} -> "
          f"{atual[maior]:.1%})"
          f"{sinal}")
    dias.append(f"{dia:%d/%m}")
    valores.append(valor)

fig, ax = plt.subplots(figsize=(6.4, 3.0))
ax.bar(dias, valores, color="#7A1F2B")
faixas = ((ATENCAO, "atenção"), (MUDANCA, "mudança"))
for limite, nome in faixas:
    ax.axhline(limite, color="black", linewidth=0.8,
               linestyle="--")
    ax.text(len(dias) - 0.5, limite, f" {nome}",
            va="bottom", ha="right", fontsize=8)
ax.set_ylabel("PSI contra 22/3 a 4/4")
ax.tick_params(axis="x", labelsize=7)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("deriva_psi.png", dpi=300)
