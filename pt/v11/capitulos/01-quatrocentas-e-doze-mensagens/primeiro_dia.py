"""O registro do primeiro dia: o que a Kelly fez com cada
rascunho, por assunto, e quanto tempo levou."""
import datetime as dt
from collections import Counter, defaultdict

from dados.trafego import do_dia

dia = do_dia(dt.date(2026, 3, 1))
por_assunto = defaultdict(Counter)
minutos = Counter()
for m in dia:
    por_assunto[m["assunto"]][m["rascunho"]] += 1
    minutos[m["rascunho"]] += m["minutos"]

colunas = ["aprovado", "corrigido", "descartado", "pessoa"]
print(f"{'assunto':11s} {'total':>5s}  "
      + " ".join(f"{h:>6s}" for h in
                 ["aprov", "corr", "desc", "pessoa"]))
tamanho = lambda a: -sum(por_assunto[a].values())
for assunto in sorted(por_assunto, key=tamanho):
    c = por_assunto[assunto]
    print(f"{assunto:11s} {sum(c.values()):5d}  "
          + " ".join(f"{c[k]:6d}" for k in colunas))
total = Counter(m["rascunho"] for m in dia)
rascunhos = len(dia) - total["pessoa"]
print(f"\nmensagens: {len(dia)}; com rascunho: {rascunhos}")
for k in colunas[:3]:
    parte = total[k] / rascunhos
    print(f"  {k:10s} {total[k]:4d}  ({parte:.0%})")
print("\nminutos da Kelly e da equipe, por situação:")
for k in colunas:
    print(f"  {k:10s} {minutos[k]:6.0f} min")
print(f"  {'total':10s} {sum(minutos.values()):6.0f} min")
