"""As cem mensagens da torcida pelo assistente que foi ao ar,
com um cronômetro em cada etapa. Grava tempos.json; os
capítulos seguintes leem esse arquivo."""
import json
import time

from assistente import resposta
from assistente.agente import agente
from assistente.atendimento import FERRAMENTAS, NO_AR, falso
from assistente.recupera import Busca
from assistente.rota import roteia
from dados.mensagens import mensagens
from falhas import inventou, repetiu

busca = Busca()
linhas = []
for n, m in enumerate(mensagens(), 1):
    t = {"n": n, "texto": m["texto"]}
    inicio = time.time()
    t["rota"] = roteia(m["texto"])
    t["roteador"] = time.time() - inicio
    if t["rota"] == "fixo":
        marca = time.time()
        achados = [busca.por_id[i]
                   for i in busca.vetor(m["texto"])[:5]]
        t["busca"] = time.time() - marca
        marca = time.time()
        _, _, uso = resposta.responde(m["texto"], achados)
        t["modelo"] = time.time() - marca
        t["lidos"] = uso.prompt_tokens
        t["gerados"] = uso.completion_tokens
    elif t["rota"] == "agente":
        marca = time.time()
        agente([{"role": "system", "content": NO_AR},
                {"role": "user", "content": m["texto"]}],
               FERRAMENTAS, executor=falso,
               guardas=[repetiu, inventou])
        t["agente"] = time.time() - marca
    t["total"] = time.time() - inicio
    linhas.append({k: round(v, 2) if isinstance(v, float)
                   else v for k, v in t.items()})
    print(f"{n:3d} {t['rota']:6s} {t['total']:5.1f} s")

with open("tempos.json", "w", encoding="utf-8") as f:
    json.dump(linhas, f, ensure_ascii=False, indent=0)
