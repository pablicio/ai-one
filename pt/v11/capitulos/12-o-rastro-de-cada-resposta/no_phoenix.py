"""Lê de volta, pela API do Phoenix, os rastros que envia.py
mandou; põe em cada resposta do modelo a decisão da Kelly,
como anotação; e confere que ela ficou guardada."""
import datetime as dt

import httpx

from dados.trafego import do_dia

API = "http://phoenix:6006/v1"
kelly = {m["id"]: m["rascunho"]
         for m in do_dia(dt.date(2026, 3, 1))}
trechos = httpx.get(f"{API}/projects/default/spans",
                    params={"limit": 100}).json()["data"]
de_quem = {t["context"]["trace_id"]: t["attributes"]
           ["mensagem.id"] for t in trechos
           if t["name"] == "mensagem"}
modelos = [t for t in trechos if t["span_kind"] == "LLM"]
print(f"trechos: {len(trechos)}; do modelo: {len(modelos)}")


def mensagem(t):
    return de_quem[t["context"]["trace_id"]]


notas = []
for t in modelos:
    decisao = kelly[mensagem(t)]
    nota = 1.0 if decisao == "aprovado" else 0.0
    notas.append({"span_id": t["context"]["span_id"],
                  "name": "kelly", "annotator_kind": "HUMAN",
                  "result": {"label": decisao, "score": nota}})
httpx.post(f"{API}/span_annotations", params={"sync": True},
           json={"data": notas})

ids = [t["context"]["span_id"] for t in modelos]
volta = httpx.get(f"{API}/projects/default/span_annotations",
                  params={"span_ids": ids}).json()
print("anotações guardadas:", len(volta["data"]))
for t in sorted(modelos, key=mensagem)[:4]:
    tokens = t["attributes"]["llm.token_count.total"]
    print(f"  {mensagem(t)}  {tokens:4d} tokens  "
          f"{kelly[mensagem(t)]}")
