"""O portão do retreino: cada candidato só vai ao registro se
vencer o modelo sem ajuste às cegas, não puser emoji e
preferir as escolhidas nos pares guardados."""
import json
import logging
from math import sqrt
from typing import Literal

import mlflow
from pydantic import BaseModel

from assistente.llm import SEM_PENSAR, cliente
from tom import com_emoji

logging.getLogger("mlflow").setLevel(logging.WARNING)
REGRAS = {"tom": 0.5, "emoji": 1, "prefere": 0.9}
CRITERIO = """Você ajuda a Dona Raimunda, do atendimento da
Garça Real, a escolher respostas para os sócios. Ela prefere a
resposta direta e calorosa, que fala como quem conhece a
arquibancada, e rejeita a que soa como comunicado oficial
("Informamos que", "fazem jus", "mediante"). Julgue só o tom,
não os fatos. Diga qual das duas ela escolheria."""


class Voto(BaseModel):
    melhor: Literal["A", "B"]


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


def piso_wilson(k, n, z=1.96):
    p = k / n
    centro = (p + z * z / (2 * n)) / (1 + z * z / n)
    meia = (z * sqrt(p * (1 - p) / n + z * z / (4 * n * n))
            / (1 + z * z / n))
    return centro - meia


def vence(respostas):
    """Às cegas, nas duas ordens: quantas o candidato vence e
    quantas foram decididas (as duas ordens concordam)."""
    vitorias = decididas = 0
    for r in respostas:
        v1 = vota(r["pergunta"], r["antes"], r["depois"])
        v2 = vota(r["pergunta"], r["depois"], r["antes"])
        if (v1 == "B") == (v2 == "A"):          # concordaram
            decididas += 1
            vitorias += v1 == "B"
    return vitorias, decididas


mlflow.set_tracking_uri("http://mlflow:5000")
c = mlflow.MlflowClient()
print("candidato  tom (piso)    emoji  prefere  portão")
for nome in ("v10", "marco", "minimo"):
    arquivo = f"respostas_{nome}.json"
    with open(arquivo, encoding="utf-8") as f:
        respostas = json.load(f)
    run = mlflow.search_runs(
        experiment_names=["tom"],
        filter_string=f"run_name = '{nome}'").iloc[0]
    k, n = vence(respostas)
    piso = piso_wilson(k, n) if n else 0.0
    emojis = com_emoji([r["depois"] for r in respostas])
    prefere = run["metrics.prefere"]
    passa = (piso > REGRAS["tom"]
             and emojis <= REGRAS["emoji"]
             and prefere >= REGRAS["prefere"])
    decisao = "aprovado" if passa else "reprovado"
    c.log_metric(run.run_id, "tom_piso", piso)
    c.set_tag(run.run_id, "portao", decisao)
    print(f"{nome:9s} {k:2d}/{n:2d} ({piso:4.0%})  "
          f"{emojis:2d}/20  {prefere:6.0%}   {decisao}")
    if passa:
        if not c.search_registered_models("name = 'tom'"):
            c.create_registered_model("tom")
        mlflow.log_dict(
            {"adaptador": f"/cache/ai-one-v11/tom-{nome}"},
            "modelo/apontador.json", run_id=run.run_id)
        v = c.create_model_version(
            "tom", source=f"runs:/{run.run_id}/modelo",
            run_id=run.run_id)
        print(f"  registrado: tom, versão {v.version}")
