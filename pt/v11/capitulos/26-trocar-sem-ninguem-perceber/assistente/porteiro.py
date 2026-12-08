"""O porteiro na frente do servidor de modelo: manda cada
pedido para a versão ativa ou, num canário, uma fração para a
nova; conta os pedidos em curso e os erros de cada versão. Um
pedido que começou numa versão termina nela."""
import random

import httpx
from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse

app = FastAPI()
estado = {"ativa": "http://azul:8080", "nova": None,
          "fracao": 0.0}
em_curso = {}        # por versão: pedidos em andamento
placar = {}          # por versão: [total, erros]


@app.post("/alvo")
async def alvo(pedido: Request):
    """{"ativa": url} troca tudo; {"nova": url, "fracao": 0.1}
    abre um canário; {"nova": null} fecha."""
    estado.update(await pedido.json())
    return estado


@app.get("/situacao")
def situacao():
    return {"estado": estado, "em_curso": em_curso,
            "placar": placar}


@app.post("/v1/chat/completions")
async def conversa(pedido: Request):
    corpo = await pedido.body()
    destino = estado["ativa"]
    if estado["nova"] and random.random() < estado["fracao"]:
        destino = estado["nova"]
    em_curso[destino] = em_curso.get(destino, 0) + 1
    conta = placar.setdefault(destino, [0, 0])
    conta[0] += 1

    url = f"{destino}/v1/chat/completions"
    tipo = {"content-type": "application/json"}

    async def repassa():
        try:
            async with httpx.AsyncClient(timeout=120) as c:
                async with c.stream("POST", url,
                                    content=corpo,
                                    headers=tipo) as r:
                    if r.status_code != 200:
                        conta[1] += 1
                        yield b'data: {"erro": true}\n\n'
                        return
                    async for pedaco in r.aiter_raw():
                        yield pedaco
        except httpx.HTTPError:
            conta[1] += 1             # a versão caiu no meio
        finally:
            em_curso[destino] -= 1

    return StreamingResponse(repassa(),
                             media_type="text/event-stream")
