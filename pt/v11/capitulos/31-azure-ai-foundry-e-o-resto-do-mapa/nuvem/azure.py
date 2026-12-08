"""Os modelos abertos do Azure AI Foundry (Llama, Mistral,
Phi e outros), pelo SDK azure-ai-inference, no contrato do
clube. SÓ CÓDIGO: pede um projeto no Foundry e uma chave."""
import json
import time

from nuvem.contrato import Chamada, Resposta


class Foundry:
    def __init__(self, endereco, chave, modelo):
        from azure.ai.inference import ChatCompletionsClient
        from azure.core.credentials import AzureKeyCredential
        self.cliente = ChatCompletionsClient(
            endpoint=endereco,
            credential=AzureKeyCredential(chave))
        self.modelo = modelo

    def conversa(self, instrucao, mensagens, ferramentas=(),
                 max_tokens=300):
        from azure.ai.inference.models import (
            ChatCompletionsToolDefinition, FunctionDefinition)
        inicio = time.time()
        opcoes = {}
        if ferramentas:
            opcoes["tools"] = [ChatCompletionsToolDefinition(
                function=FunctionDefinition(
                    name=f.nome, description=f.descricao,
                    parameters=f.parametros))
                for f in ferramentas]
        r = self.cliente.complete(
            model=self.modelo, max_tokens=max_tokens,
            temperature=0, **opcoes,
            messages=[{"role": "system",
                       "content": instrucao}, *mensagens])
        m = r.choices[0].message
        chamadas = [Chamada(c.function.name,
                            json.loads(c.function.arguments),
                            c.id)
                    for c in m.tool_calls or []]
        return Resposta(m.content or "", chamadas,
                        r.usage.prompt_tokens,
                        r.usage.completion_tokens,
                        time.time() - inicio)
