"""A semana do primeiro clássico, de 1º a 7 de março, com o
cache na frente do assistente. Só entram as mensagens do
caminho fixo sem número de sócio. A resposta guardada certa é
a do mesmo molde (apêndice A4)."""
import datetime as dt
from functools import cache

from assistente.cache import Cache, pessoal
from assistente.vetores import Embedding
from dados.trafego import temporada

e5 = Embedding("e5-small")


class Memo:
    """O embedding de cada texto, calculado uma vez só."""
    @cache
    def um(self, texto):
        return e5.perguntas([texto])[0]

    def perguntas(self, textos):
        return [self.um(t) for t in textos]


fim = dt.date(2026, 3, 7)
semana = [m for m in temporada() if m["quando"].date() <= fim]
cabem = [m for m in semana
         if m["rota"] == "fixo" and not pessoal(m["texto"])]
print(f"mensagens na semana: {len(semana)}; "
      f"podem usar o cache: {len(cabem)}")
memo, agora = Memo(), [0.0]
print("limiar  do cache  erradas  (das servidas)")
for limiar in (None, 0.97, 0.95, 0.93, 0.90, 0.85):
    c = Cache("2026-03", memo, limiar,
              relogio=lambda: agora[0])
    servidas = erradas = 0
    exemplos = []
    for m in cabem:
        agora[0] = m["quando"].timestamp()
        achado = c.busca(m["texto"], "2026-03")
        if achado is None:
            c.guarda(m["texto"], m["molde"])
            continue
        servidas += 1
        if achado[0] != m["molde"]:
            erradas += 1
            exemplos.append((m["molde"], achado))
    nome = "exato" if limiar is None else f"{limiar:.2f}"
    print(f"{nome:6s} {servidas / len(cabem):8.0%} "
          f"{erradas:8d}  ({erradas / servidas:.1%})")

print("\ntrês erros do limiar 0,85:")
for pergunta, (servida, nota) in exemplos[:3]:
    print(f"  perguntou: {pergunta}")
    print(f"  recebeu a de: {servida} ({nota:.3f})")
