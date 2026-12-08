import json
import re
from math import sqrt
from pathlib import Path
from typing import Literal

from pydantic import BaseModel

from assistente.llm import SEM_PENSAR, cliente
from dados.pares_raimunda import PARES


class Voto(BaseModel):
    melhor: Literal["A", "B"]


CRITERIO = """Você ajuda a Dona Raimunda, do atendimento da
Garça Real, a escolher respostas para os sócios. Ela prefere a
resposta direta e calorosa, que fala como quem conhece a
arquibancada, e rejeita a que soa como comunicado oficial
("Informamos que", "fazem jus", "mediante"). Julgue só o tom,
não os fatos. Diga qual das duas ela escolheria."""
FORMATO = {"type": "json_schema", "json_schema": {
    "name": "voto", "schema": Voto.model_json_schema()}}


def vota(pergunta, a, b):
    texto = (f"Pergunta do sócio: {pergunta}\n\n"
             f"Resposta A: {a}\n\nResposta B: {b}")
    r = cliente().chat.completions.create(
        model="local", temperature=0, max_tokens=20,
        messages=[{"role": "system", "content": CRITERIO},
                  {"role": "user", "content": texto}],
        response_format=FORMATO, extra_body=SEM_PENSAR)
    return Voto.model_validate_json(
        r.choices[0].message.content).melhor


def wilson(k, n, z=1.96):
    p = k / n
    centro = (p + z * z / (2 * n)) / (1 + z * z / n)
    meia = (z * sqrt(p * (1 - p) / n + z * z / (4 * n * n))
            / (1 + z * z / n))
    return centro - meia, centro + meia


respostas = json.loads(Path("respostas_tom.json").read_text(
    encoding="utf-8"))
placar = {"depois": 0, "antes": 0, "empate": 0}
for r in respostas:
    # as duas ordens: um juiz que prefere a posição empata
    v1 = vota(r["pergunta"], r["antes"], r["depois"])
    v2 = vota(r["pergunta"], r["depois"], r["antes"])
    escolhas = {"A": "antes", "B": "depois"}[v1], \
        {"A": "depois", "B": "antes"}[v2]
    if escolhas[0] == escolhas[1]:
        placar[escolhas[0]] += 1
    else:
        placar["empate"] += 1
n = len(respostas)
print(f"{n} perguntas, julgadas às cegas nas duas ordens")
for lado, k in placar.items():
    print(f"  {lado:7s} {k:2d}")
decididas = placar["depois"] + placar["antes"]
if decididas:
    baixo, alto = wilson(placar["depois"], decididas)
    print(f"o DPO vence {placar['depois']} de {decididas} "
          f"decididas; intervalo de {baixo:.0%} a {alto:.0%}")

# o que mudou além do tom: emojis, que nenhum par tem
EMOJI = re.compile(f"[{chr(0x1F300)}-{chr(0x1FAFF)}"
                   f"{chr(0x2600)}-{chr(0x27BF)}]")
for lado in ("antes", "depois"):
    k = sum(bool(EMOJI.search(r[lado])) for r in respostas)
    print(f"respostas com emoji, {lado}: {k} de {n}")
k = sum(bool(EMOJI.search(b + r)) for _, b, r in PARES)
print(f"pares com emoji: {k} de {len(PARES)}")
