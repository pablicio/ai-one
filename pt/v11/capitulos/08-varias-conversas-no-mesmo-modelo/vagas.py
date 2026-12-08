"""Oito pedidos ao mesmo tempo, num servidor de modelo com 1,
2, 4 e 8 vagas. Cada pedido é o do caminho fixo: os trechos da
busca e a pergunta. O servidor da pilha fica parado enquanto
este programa roda o seu."""
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor

import httpx

from assistente import resposta
from assistente.llm import SEM_PENSAR
from assistente.recupera import Busca
from dados.mensagens import mensagens

MODELO = "/cache/modelos/Qwen3.5-4B-Q4_K_M.gguf"
busca = Busca()
perguntas = [m["texto"] for m in mensagens()
             if m["rota"] == "fixo"][:8]
pedidos = []
for p in perguntas:
    achados = [busca.por_id[i] for i in busca.vetor(p)[:5]]
    pedidos.append(f"Trechos:\n\n{resposta.trechos(achados)}"
                   f"\n\nPergunta: {p}")


def sobe(vagas):
    proc = subprocess.Popen(
        ["llama", "serve", "-m", MODELO, "--port", "8081",
         "-t", "8", "-c", str(1024 * vagas),
         "-np", str(vagas),
         "--jinja", "--cache-ram", "0"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    while True:
        try:
            if httpx.get("http://localhost:8081/health"
                         ).status_code == 200:
                return proc
        except httpx.HTTPError:
            pass
        time.sleep(1)


def pede(pedido):
    inicio = time.time()
    mensagens = [{"role": "system",
                  "content": resposta.SISTEMA},
                 {"role": "user", "content": pedido}]
    corpo = {"model": "local", "temperature": 0,
             "max_tokens": 60, "cache_prompt": False,
             "messages": mensagens, **SEM_PENSAR}
    url = "http://localhost:8081/v1/chat/completions"
    r = httpx.post(url, json=corpo, timeout=600)
    return time.time() - inicio, r.json()["timings"]


print("vagas  total  por pedido  o último  tokens/s escritos")
for vagas in (1, 2, 4, 8):
    proc = sobe(vagas)
    inicio = time.time()
    with ThreadPoolExecutor(8) as todos:
        resultados = list(todos.map(pede, pedidos))
    total = time.time() - inicio
    proc.terminate()
    proc.wait()
    tempos = [s for s, _ in resultados]
    escritos = sum(t["predicted_n"] for _, t in resultados)
    media = sum(tempos) / 8
    print(f"{vagas:5d} {total:6.0f} s {media:8.0f} s "
          f"{max(tempos):7.0f} s {escritos / total:10.1f}")
