"""Publica o roteador num endpoint do SageMaker. SÓ CÓDIGO:
este programa não roda no livro (pede uma conta AWS, um
bucket S3, uma função IAM e um repositório ECR com a imagem).
O contêiner que ele publica é o que confere_contrato.py
testou localmente."""
import tarfile

import boto3

REGIAO = "sa-east-1"              # São Paulo
CONTA = "123456789012"            # a do clube
BUCKET = "garca-real-modelos"
IMAGEM = (f"{CONTA}.dkr.ecr.{REGIAO}.amazonaws.com/"
          "roteador:0572acd7dda9")   # a impressão do GGUF
FUNCAO = f"arn:aws:iam::{CONTA}:role/sagemaker-roteador"

# 1. o modelo vira model.tar.gz no S3 (o SageMaker o abre
#    em /opt/ml/model dentro do contêiner)
with tarfile.open("model.tar.gz", "w:gz") as t:
    t.add("/cache/modelos/roteador-0.6B-Q8_0.gguf",
          arcname="roteador-0.6B-Q8_0.gguf")
boto3.client("s3", region_name=REGIAO).upload_file(
    "model.tar.gz", BUCKET, "roteador/v2/model.tar.gz")

sm = boto3.client("sagemaker", region_name=REGIAO)
# 2. o modelo: a imagem mais os artefatos
sm.create_model(
    ModelName="roteador-v2", ExecutionRoleArn=FUNCAO,
    PrimaryContainer={
        "Image": IMAGEM,
        "ModelDataUrl":
            f"s3://{BUCKET}/roteador/v2/model.tar.gz"})

# 3. a configuração: tempo real, numa máquina sem GPU
sm.create_endpoint_config(
    EndpointConfigName="roteador-v2-tempo-real",
    ProductionVariants=[{
        "VariantName": "principal",
        "ModelName": "roteador-v2",
        "InstanceType": "ml.c6i.xlarge",
        "InitialInstanceCount": 1}])
#    sem servidor, a alternativa para tráfego pequeno:
#    "ServerlessConfig": {"MemorySizeInMB": 3072,
#                         "MaxConcurrency": 4}

# 4. o endpoint (a troca de versão é update_endpoint)
sm.create_endpoint(
    EndpointName="roteador",
    EndpointConfigName="roteador-v2-tempo-real")

# 5. chamar
rt = boto3.client("sagemaker-runtime", region_name=REGIAO)
r = rt.invoke_endpoint(
    EndpointName="roteador", ContentType="application/json",
    Body=b'{"texto": "meu check-in sumiu"}')
print(r["Body"].read())
