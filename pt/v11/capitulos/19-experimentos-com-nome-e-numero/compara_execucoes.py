"""A original e a refeita: mesma instrução (mesma impressão),
mesmo modelo, temperatura 0. Quais mensagens mudaram de rota
entre uma e outra?"""
import json

import mlflow

mlflow.set_tracking_uri("http://mlflow:5000")
execucoes = mlflow.search_runs(
    experiment_names=["roteador"],
    filter_string="params.instrucao = '0a8849d7e129'",
    order_by=["attributes.start_time ASC"])


def erros(run_id):
    texto = mlflow.artifacts.load_text(
        f"runs:/{run_id}/erros.json")
    return {e["texto"]: e["dada"] for e in json.loads(texto)}


original, refeita = (erros(r) for r in execucoes["run_id"])
print(f"execuções com a mesma instrução: {len(execucoes)}")
print(f"erros: original {len(original)}, "
      f"refeita {len(refeita)}")
for texto in sorted(original.keys() ^ refeita.keys()):
    so = "só na original" if texto in original else \
        "só na refeita"
    print(f"- {so}: {texto[:44]}")
