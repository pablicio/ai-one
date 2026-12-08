"""O registro de modelos do roteador no MLflow: cada versão
com a origem, a linhagem e a medida; o apelido "producao" diz
qual está no ar, e trocá-lo é promover ou rebaixar."""
import hashlib
import json
import logging

import mlflow
from mlflow import MlflowClient

logging.getLogger("mlflow").setLevel(logging.WARNING)
mlflow.set_tracking_uri("http://mlflow:5000")
mlflow.set_experiment("roteador")
c = MlflowClient()
NOME = "roteador"
medidas = json.load(open("medidas.json"))
feitos = json.load(open("modelos.json"))
LINHAGEM = {
    "Qwen3.5-4B-Q4_K_M": {
        "base": "Qwen/Qwen3.5-4B", "ajuste": "nenhum",
        "instrucao": "rotulos.INSTRUCAO"},
    "roteador-0.6B-Q8_0": {
        "base": "Qwen/Qwen3-0.6B",
        "ajuste": "LoRA r=8, adaptador c4c108e04fb0",
        "treino": "dados/treino_rotas.py (volume 10)",
        "conversor": "llama.cpp b12030, f16 -> Q8_0",
        "arquivo": feitos.get("roteador-0.6B-Q8_0", {})
                         .get("impressao", "?")},
}

h = hashlib.sha256()
with open("/cache/modelos/Qwen3.5-4B-Q4_K_M.gguf", "rb") as f:
    for bloco in iter(lambda: f.read(1 << 20), b""):
        h.update(bloco)
LINHAGEM["Qwen3.5-4B-Q4_K_M"]["arquivo"] = h.hexdigest()[:12]

if not c.search_registered_models(f"name = '{NOME}'"):
    c.create_registered_model(NOME)
for modelo, tags in LINHAGEM.items():
    # o registro guarda um apontador; o arquivo fica no volume
    apontador = {"arquivo": f"/cache/modelos/{modelo}.gguf",
                 "impressao": tags.get("arquivo", "")}
    with mlflow.start_run(run_name=modelo) as execucao:
        mlflow.log_params(tags)
        mlflow.log_metrics(medidas[modelo])
        mlflow.log_dict(apontador, "modelo/apontador.json")
    v = c.create_model_version(
        NOME, source=f"runs:/{execucao.info.run_id}/modelo",
        run_id=execucao.info.run_id, tags=tags)
    print(f"versão {v.version}: {modelo}")


def no_ar():
    v = c.get_model_version_by_alias(NOME, "producao")
    m = c.get_run(v.run_id).data.metrics
    apontador = mlflow.artifacts.load_dict(
        f"runs:/{v.run_id}/modelo/apontador.json")
    arquivo = apontador["arquivo"].rsplit("/", 1)[-1]
    return (f"versão {v.version}, {arquivo} "
            f"({m['acerto']:.0%}, {m['segundos']:.2f} s)")


c.set_registered_model_alias(NOME, "producao", "1")
print("\nno ar:", no_ar())
c.set_registered_model_alias(NOME, "anterior", "1")
c.set_registered_model_alias(NOME, "producao", "2")
print("promovida:", no_ar())
c.set_registered_model_alias(NOME, "producao", "1")
print("rebaixada:", no_ar())
c.set_registered_model_alias(NOME, "producao", "2")
print("de volta ao ar:", no_ar())
