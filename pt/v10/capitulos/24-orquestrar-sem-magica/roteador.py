import json
import time
from collections import Counter
from pathlib import Path

from assistente.rota import roteia
from dados.mensagens import mensagens

# segundos por mensagem, medidos nos capítulos 14 e 21
CUSTO = {"fixo": 10.0, "agente": 15.9, "pessoa": 0.0}

lote = mensagens()
inicio = time.time()
previstas = [roteia(m["texto"]) for m in lote]
s = (time.time() - inicio) / len(lote)
certas = sum(p == m["rota"] for p, m in zip(previstas, lote))
print(f"roteador: {certas}/{len(lote)} certas, {s:.1f} s cada")
erros = Counter((m["rota"], p) for p, m in zip(previstas, lote)
                if p != m["rota"])
for (certa, prevista), n in erros.most_common():
    print(f"  {n:2d} de {certa} mandadas para {prevista}")

reais = Counter(m["rota"] for m in lote)
print("\nrota     mensagens  segundos")
for rota in ("fixo", "agente", "pessoa"):
    print(f"{rota:8s} {reais[rota]:9d} {CUSTO[rota]:9.1f}")
tudo_agente = CUSTO["agente"]
roteado = s + sum(CUSTO[p] for p in previstas) / len(lote)
print(f"\ntudo pelo agente: {tudo_agente:.1f} s por mensagem")
print(f"com o roteador:   {roteado:.1f} s por mensagem")
# as rotas previstas, para o capítulo 27 ler os erros
Path("rotas_4b.json").write_text(json.dumps(previstas))
