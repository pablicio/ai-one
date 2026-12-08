"""O gabarito de janeiro contra o tráfego de março: a parte de
cada assunto num e noutro. As categorias do gabarito do volume
10 são levadas aos assuntos do tráfego pela tabela ASSUNTO."""
from collections import Counter

from dados.gabarito import gabarito
from dados.trafego import temporada

ASSUNTO = {"check-in": "check-in", "planos": "plano",
           "cancelamento": "plano", "ingressos": "ingresso",
           "dependentes": "dependente",
           "acompanhante": "dependente",
           "varios passos": "dependente",
           "estadio": "estadio",
           "conduta": "estadio", "recusa: atleta": "atleta",
           "recusa: fora": "outro", "atendimento": "outro"}

no_gabarito = Counter(ASSUNTO[i["categoria"]]
                      for i in gabarito())
em_marco = Counter(m["assunto"] for m in temporada()
                   if m["quando"].month == 3
                   and m["rascunho"] != "pessoa")
total_g = sum(no_gabarito.values())
total_m = sum(em_marco.values())
print("assunto     gabarito   março   diferença")
for a, n in em_marco.most_common():
    g = no_gabarito[a] / total_g
    m = n / total_m
    print(f"{a:11s} {g:8.0%} {m:7.0%} {m - g:+10.0%}")
