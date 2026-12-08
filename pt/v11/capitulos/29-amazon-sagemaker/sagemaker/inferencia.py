"""O roteador no contrato do SageMaker: o serviço escuta na
porta 8080, responde GET /ping (pronto ou não) e POST
/invocations (a rota de uma mensagem). O modelo fica em
/opt/ml/model, onde o SageMaker descompacta os artefatos."""
import subprocess
import time

import httpx
from fastapi import FastAPI, Response
from pydantic import BaseModel

from assistente.rotulos import INSTRUCAO

MODELO = "/opt/ml/model/roteador-0.6B-Q8_0.gguf"
LLAMA = "http://localhost:8081"
GRAMATICA = 'root ::= "fixo" | "agente" | "pessoa"'
servidor = subprocess.Popen(
    ["llama-server", "-m", MODELO, "--port", "8081",
     "-np", "4", "-c", "4096", "-t", "4"],
    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
app = FastAPI()


class Pedido(BaseModel):
    texto: str


@app.get("/ping")
def ping():
    """200 só depois de o modelo carregar: é a sonda."""
    try:
        ok = httpx.get(f"{LLAMA}/health").status_code == 200
    except httpx.TransportError:
        ok = False
    return Response(status_code=200 if ok else 503)


@app.post("/invocations")
def invocations(pedido: Pedido):
    inicio = time.time()
    corpo = {"max_tokens": 4, "temperature": 0,
             "grammar": GRAMATICA,
             "messages": [
                 {"role": "system", "content": INSTRUCAO},
                 {"role": "user", "content": pedido.texto}],
             "chat_template_kwargs": {
                 "enable_thinking": False}}
    r = httpx.post(f"{LLAMA}/v1/chat/completions", json=corpo,
                   timeout=60)
    rota = r.json()["choices"][0]["message"]["content"]
    return {"rota": rota,
            "segundos": round(time.time() - inicio, 2)}
