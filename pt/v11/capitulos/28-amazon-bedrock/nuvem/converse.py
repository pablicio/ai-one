"""A API Converse do Amazon Bedrock: um formato só para os
modelos de vários fabricantes que o Bedrock hospeda. Traduz o
contrato do clube para ela e de volta."""
import time

from nuvem.contrato import Chamada, Resposta


def em_converse(ferramentas):
    return {"tools": [{"toolSpec": {
        "name": f.nome, "description": f.descricao,
        "inputSchema": {"json": f.parametros}}}
        for f in ferramentas]}


def em_blocos(mensagens):
    """{"role", "content": texto} vira o formato de blocos."""
    return [{"role": m["role"], "content": [{"text":
                                             m["content"]}]}
            for m in mensagens]


class Converse:
    def __init__(self, cliente, modelo):
        # cliente: boto3.client("bedrock-runtime", região)
        self.cliente, self.modelo = cliente, modelo

    def conversa(self, instrucao, mensagens, ferramentas=(),
                 max_tokens=300):
        inicio = time.time()
        opcoes = {"toolConfig": em_converse(ferramentas)} \
            if ferramentas else {}
        r = self.cliente.converse(
            modelId=self.modelo, system=[{"text": instrucao}],
            messages=em_blocos(mensagens),
            inferenceConfig={"maxTokens": max_tokens,
                             "temperature": 0}, **opcoes)
        blocos = r["output"]["message"]["content"]
        texto = "".join(b.get("text", "") for b in blocos)
        chamadas = [Chamada(b["toolUse"]["name"],
                            b["toolUse"]["input"],
                            b["toolUse"]["toolUseId"])
                    for b in blocos if "toolUse" in b]
        uso = r["usage"]
        return Resposta(texto, chamadas, uso["inputTokens"],
                        uso["outputTokens"],
                        time.time() - inicio)
