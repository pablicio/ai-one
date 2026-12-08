"""As cem mensagens da torcida pelo assistente completo, com o
relógio ligado: roteador, caminho fixo, agente (com o chamado
de mentira do capítulo 26) ou pessoa."""
import time
from collections import defaultdict

from assistente.agente import agente
from assistente.atende import atende
from assistente.atendimento import FERRAMENTAS, NO_AR, falso
from assistente.recupera import Busca
from assistente.rota import roteia
from dados.mensagens import mensagens
from falhas import inventou, repetiu

busca = Busca()
tempos = defaultdict(list)
todos = []
for m in mensagens():
    inicio = time.time()
    rota = roteia(m["texto"])
    if rota == "fixo":
        atende(m["texto"], busca)
    elif rota == "agente":
        agente([{"role": "system", "content": NO_AR},
                {"role": "user", "content": m["texto"]}],
               FERRAMENTAS, executor=falso,
               guardas=[repetiu, inventou])
    s = time.time() - inicio           # pessoa: só o roteador
    tempos[rota].append(s)
    todos.append(s)

print("rota     mensagens  segundos médios")
for rota in ("fixo", "agente", "pessoa"):
    lista = tempos[rota]
    print(f"{rota:8s} {len(lista):9d} "
          f"{sum(lista) / len(lista):16.1f}")
todos.sort()
print(f"\nmédia por mensagem: {sum(todos) / len(todos):.1f} s")
print(f"9 em cada 10 em até: {todos[89]:.1f} s")
print(f"passaram de 15 s:    {sum(s > 15 for s in todos)}")
