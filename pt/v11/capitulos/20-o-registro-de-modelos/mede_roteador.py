"""Cada versão do roteador num servidor do llama.cpp só para
ela, com a mesma instrução e a saída presa às três rotas:
acerto nas cem mensagens, segundos por mensagem e memória."""
import json
import subprocess
import time
from pathlib import Path

import httpx
from openai import OpenAI

from assistente.rotulos import INSTRUCAO
from dados.mensagens import mensagens

MODELOS = ["Qwen3.5-4B-Q4_K_M", "roteador-0.6B-F16",
           "roteador-0.6B-Q8_0", "roteador-0.6B-Q4_K_M"]
GRAMATICA = 'root ::= "fixo" | "agente" | "pessoa"'
URL = "http://localhost:8091"


def sobe(nome):
    """Sobe o servidor e espera a sonda dizer que carregou."""
    arquivo = Path("/cache/modelos") / f"{nome}.gguf"
    p = subprocess.Popen(
        ["llama-server", "-m", arquivo, "--port", "8091",
         "-np", "1", "-c", "2048", "-t", "4"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    while True:
        try:
            if httpx.get(f"{URL}/health").status_code == 200:
                return p
        except httpx.TransportError:
            pass
        time.sleep(0.5)


def memoria(p):
    """A memória residente do processo do servidor, em MB."""
    for linha in open(f"/proc/{p.pid}/status"):
        if linha.startswith("VmRSS"):
            return int(linha.split()[1]) / 1024


def rota(cliente, texto):
    r = cliente.chat.completions.create(
        model="local", temperature=0, max_tokens=4,
        messages=[{"role": "system", "content": INSTRUCAO},
                  {"role": "user", "content": texto}],
        extra_body={"grammar": GRAMATICA,
                    "chat_template_kwargs":
                    {"enable_thinking": False}})
    return r.choices[0].message.content


teste = mensagens()
cliente = OpenAI(base_url=f"{URL}/v1", api_key="local")
medidas = {}
print("modelo                acerto  s/msg  memória")
for nome in MODELOS:
    servidor = sobe(nome)
    rota(cliente, "oi")                  # aquece
    inicio = time.time()
    certas = sum(rota(cliente, m["texto"]) == m["rota"]
                 for m in teste)
    s = (time.time() - inicio) / len(teste)
    medidas[nome] = {"acerto": certas / 100, "segundos": s,
                     "memoria_mb": memoria(servidor)}
    print(f"{nome:21s} {certas:4d}%  {s:5.2f}  "
          f"{medidas[nome]['memoria_mb']:5.0f} MB")
    servidor.terminate()
    servidor.wait()

with open("medidas.json", "w") as f:
    json.dump(medidas, f, indent=1)
