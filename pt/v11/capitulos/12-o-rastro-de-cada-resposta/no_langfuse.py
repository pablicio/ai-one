"""Lê de volta, pela API do Langfuse, os rastros que envia.py
mandou; põe em cada rastro a decisão da Kelly, como nota; e
confere que ela ficou guardada."""
import datetime as dt
import time

import httpx

from dados.trafego import do_dia

API = "http://web:3000/api/public"
CHAVE = ("pk-lf-livro", "sk-lf-livro")    # só no livro
kelly = {m["id"]: m["rascunho"]
         for m in do_dia(dt.date(2026, 3, 1))}


def pega(caminho, **params):
    return httpx.get(f"{API}/{caminho}", params=params,
                     auth=CHAVE).json()["data"]


rastros = pega("traces", limit=50)
geracoes = pega("observations", type="GENERATION", limit=50)
print(f"rastros: {len(rastros)}; respostas do modelo: "
      f"{len(geracoes)}")

de_quem = {}
for r in rastros:
    trechos = pega("observations", traceId=r["id"], limit=10)
    raiz = [o for o in trechos if o["name"] == "mensagem"][0]
    de_quem[r["id"]] = raiz["metadata"]["attributes"][
        "mensagem.id"]
for r in rastros:
    httpx.post(f"{API}/scores", auth=CHAVE, json={
        "id": f"kelly-{r['id']}",      # a mesma nota, uma vez
        "traceId": r["id"], "name": "kelly",
        "value": kelly[de_quem[r["id"]]],
        "dataType": "CATEGORICAL"})
time.sleep(10)                  # as notas entram por uma fila
print("notas guardadas:", len(pega("scores", name="kelly")))
ordem = sorted(geracoes, key=lambda g: de_quem[g["traceId"]])
for g in ordem[:4]:
    quem = de_quem[g["traceId"]]
    tokens = g["usageDetails"].get("total", 0)
    print(f"  {quem}  {tokens:4d} tokens  {kelly[quem]}")
