"""A porta do assistente: o webhook do provedor. Confere a
assinatura, põe a mensagem na fila e responde na hora; quem
escreve o rascunho são os trabalhadores."""
import json
from functools import cache

from fastapi import FastAPI, Header, HTTPException, Request

from assistente import fila
from assistente.identidade import assinatura_ok

app = FastAPI()


@cache
def banco():
    return fila.conecta()


@app.post("/webhook")
async def webhook(pedido: Request, assinatura: str | None =
                  Header(None, alias="X-Hub-Signature-256")):
    corpo = await pedido.body()
    if not assinatura_ok(corpo, assinatura):
        raise HTTPException(401, "assinatura inválida")
    msg = json.loads(corpo)
    nova = fila.poe(banco(), msg["id"], msg)
    return {"recebida": msg["id"], "nova": nova}


@app.get("/saude")
def saude():
    return {"ok": True}
