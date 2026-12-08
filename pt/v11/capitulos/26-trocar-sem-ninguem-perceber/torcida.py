"""A torcida durante uma troca: 38 conversas ao mesmo tempo,
cada uma pedindo uma resposta atrás da outra pelo porteiro,
por um tempo fixo. Cada resposta termina completa, cortada no
meio ou com erro. uso: python torcida.py SEGUNDOS"""
import asyncio
import json
import sys
import time
from collections import Counter

import httpx

PORTEIRO = "http://porteiro:8000/v1/chat/completions"
PEDIDO = {"model": "local", "max_tokens": 48, "stream": True,
          "temperature": 0,
          "messages": [{"role": "user", "content":
                        "Explique em três frases o que é o "
                        "check-in do sócio-torcedor."}],
          "chat_template_kwargs": {"enable_thinking": False}}
resultados = []


async def uma(cliente):
    inicio, recebeu = time.time(), False
    try:
        async with cliente.stream("POST", PORTEIRO,
                                  json=PEDIDO) as r:
            async for linha in r.aiter_lines():
                if '"erro"' in linha:
                    return "erro", inicio
                if linha == "data: [DONE]":
                    return "completa", inicio
                recebeu = recebeu or linha.startswith("data:")
    except httpx.HTTPError:
        pass
    return ("cortada" if recebeu else "erro"), inicio


async def conversa(cliente, fim):
    while time.time() < fim:
        situacao, inicio = await uma(cliente)
        resultados.append((round(inicio, 2), situacao))
        if situacao != "completa":
            await asyncio.sleep(1)       # o torcedor reenvia


async def principal(segundos):
    fim = time.time() + segundos
    async with httpx.AsyncClient(timeout=120) as cliente:
        await asyncio.gather(*(conversa(cliente, fim)
                               for _ in range(38)))


asyncio.run(principal(float(sys.argv[1])))
contagem = Counter(s for _, s in resultados)
print(json.dumps({"respostas": len(resultados),
                  **contagem}, ensure_ascii=False))
with open("torcida.json", "w") as f:
    json.dump(resultados, f)
