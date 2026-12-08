"""A porta do assistente: o webhook do provedor. Confere a
assinatura, põe a mensagem na fila e responde na hora. A
conversa com o banco vai para uma linha de execução, com a sua
conexão: o laço de eventos não para enquanto o banco pensa."""
import json
import threading

from fastapi import FastAPI, Header, HTTPException, Request
from starlette.concurrency import run_in_threadpool

from assistente import fila
from assistente.identidade import assinatura_ok

app = FastAPI()
local = threading.local()        # uma conexão por linha


def poe(id, msg):
    if not hasattr(local, "db"):
        local.db = fila.conecta()
    return fila.poe(local.db, id, msg)


@app.post("/webhook")
async def webhook(pedido: Request, assinatura: str | None =
                  Header(None, alias="X-Hub-Signature-256")):
    corpo = await pedido.body()
    if not assinatura_ok(corpo, assinatura):
        raise HTTPException(401, "assinatura inválida")
    msg = json.loads(corpo)
    nova = await run_in_threadpool(poe, msg["id"], msg)
    return {"recebida": msg["id"], "nova": nova}


@app.get("/saude")
def saude():
    return {"ok": True}
