"""As peças gerenciadas do Bedrock que fariam o trabalho das
peças do clube. SÓ CÓDIGO: pedem uma base de conhecimento e
uma guarda criadas no console, com os ids abaixo."""
import boto3

REGIAO = "sa-east-1"
BASE = "KB-REGULAMENTO"          # o id da Knowledge Base
GUARDA = "GR-ASSISTENTE"         # o id da Guardrail


def busca(pergunta, temporada=2026, k=5):
    """O lugar da busca do clube (cap. 21): os k trechos mais
    próximos, só da temporada pedida, como no teste da
    temporada errada do volume 10."""
    cliente = boto3.client("bedrock-agent-runtime",
                           region_name=REGIAO)
    r = cliente.retrieve(
        knowledgeBaseId=BASE,
        retrievalQuery={"text": pergunta},
        retrievalConfiguration={"vectorSearchConfiguration": {
            "numberOfResults": k,
            "filter": {"equals": {"key": "temporada",
                                  "value": temporada}}}})
    return [(t["content"]["text"], t["score"])
            for t in r["retrievalResults"]]


def confere(texto, de_onde="OUTPUT"):
    """O lugar das guardas do clube (cap. 35): a Guardrail
    aplicada a um texto, fora de qualquer chamada."""
    cliente = boto3.client("bedrock-runtime",
                           region_name=REGIAO)
    r = cliente.apply_guardrail(
        guardrailIdentifier=GUARDA, guardrailVersion="1",
        source=de_onde, content=[{"text": {"text": texto}}])
    return r["action"] == "NONE"     # passou sem intervenção
