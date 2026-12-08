"""O relatório da temporada, de 1º de março a 2 de maio: o
tráfego, o que a Kelly fez com os rascunhos, os erros graves,
o que foi para uma pessoa, o custo e a semana da final. Tudo
do gerador da temporada (apêndice A4) e das medidas do
livro."""
import datetime as dt
from collections import Counter

import matplotlib.pyplot as plt

from dados.trafego import INICIO, temporada

SERVIDOR_MES = 385.90           # capítulo 13
msgs = temporada()
n = len(msgs)
meses = Counter(m["quando"].month for m in msgs)
rascunho = Counter(m["rascunho"] for m in msgs)
graves = sum(m["grave"] for m in msgs)
canais = Counter(m["canal"] for m in msgs)
final = [m for m in msgs
         if m["quando"].date() >= dt.date(2026, 4, 26)]
sozinhas = [m for m in msgs if m["assunto"] == "estadio"
            and m["quando"].date() >= dt.date(2026, 4, 6)]

print(f"mensagens: {n:,}".replace(",", "."))
print("  por mês:", ", ".join(
    f"{['', '', '', 'mar', 'abr', 'mai'][k]} {v}"
    for k, v in sorted(meses.items())))
print("  por canal:", ", ".join(
    f"{c} {v / n:.0%}" for c, v in canais.most_common()))
print("o que a Kelly fez com os rascunhos:")
for situacao, k in rascunho.most_common():
    print(f"  {situacao:11s} {k:6d}  {k / n:5.1%}")
print(f"erros graves corrigidos a tempo: {graves} "
      f"({graves / n:.2%} das mensagens)")
print(f"respondidas sozinhas (estádio, desde 6/4): "
      f"{len(sozinhas)}")
print(f"semana da final: {len(final)} mensagens "
      f"({len(final) / n:.0%} da temporada)")
dias = (dt.date(2026, 5, 2) - INICIO).days + 1
custo = SERVIDOR_MES * dias / 30
print(f"custo do servidor na temporada: R$ {custo:.2f}")
print(f"  por mensagem: R$ {custo / n:.4f}")

semanas = Counter((m["quando"].date() - INICIO).days // 7
                  for m in msgs)
fig, ax = plt.subplots(figsize=(6.4, 2.8))
x = sorted(semanas)
ax.bar([INICIO + dt.timedelta(weeks=s) for s in x],
       [semanas[s] for s in x], width=5, color="#7A1F2B")
ax.set_ylabel("mensagens por semana")
ax.spines[["top", "right"]].set_visible(False)
fig.autofmt_xdate()
fig.tight_layout()
fig.savefig("temporada.png", dpi=300)
