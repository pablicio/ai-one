"""O laço de retreino do capítulo 22 como um pipeline do
Vertex AI Pipelines (Kubeflow Pipelines, kfp 2). SÓ CÓDIGO:
pede um projeto do Google Cloud, um bucket e a imagem do
treino no Artifact Registry. Cada passo é o mesmo programa do
capítulo 22, com os arquivos passados por argumento."""
from kfp import compiler, dsl

IMAGEM = ("southamerica-east1-docker.pkg.dev/garca-real/"
          "assistente/retreino:b8a78f5910d3")


@dsl.container_component
def correcoes(pares: dsl.Output[dsl.Dataset]):
    return dsl.ContainerSpec(
        image=IMAGEM, command=["python", "correcoes.py"],
        args=["--saida", pares.path])


@dsl.container_component
def treina(nome: str, pares: dsl.Input[dsl.Dataset],
           respostas: dsl.Output[dsl.Artifact]):
    return dsl.ContainerSpec(
        image=IMAGEM, command=["python", "retreino.py"],
        args=[nome, "--pares", pares.path,
              "--saida", respostas.path])


@dsl.container_component
def portao(v10: dsl.Input[dsl.Artifact],
           marco: dsl.Input[dsl.Artifact],
           minimo: dsl.Input[dsl.Artifact]):
    return dsl.ContainerSpec(
        image=IMAGEM, command=["python", "portao_tom.py"],
        args=[v10.path, marco.path, minimo.path])


@dsl.pipeline(name="retreino-do-tom")
def retreino():
    pares = correcoes().outputs["pares"]
    feitos = {}
    for nome in ("v10", "marco", "minimo"):  # em paralelo
        passo = treina(nome=nome, pares=pares)
        passo.set_memory_limit("6G").set_cpu_limit("4")
        feitos[nome] = passo.outputs["respostas"]
    portao(**feitos)


if __name__ == "__main__":
    compiler.Compiler().compile(retreino, "retreino.yaml")
    from google.cloud import aiplatform
    aiplatform.init(project="garca-real",
                    location="southamerica-east1")
    aiplatform.PipelineJob(
        display_name="retreino-do-tom",
        template_path="retreino.yaml",
        pipeline_root="gs://garca-real-pipelines").submit()
