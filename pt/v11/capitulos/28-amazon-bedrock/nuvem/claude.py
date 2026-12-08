"""O Claude em qualquer plataforma: a API da Anthropic, o
Amazon Bedrock, o Google Vertex AI ou o Microsoft Foundry. Os
quatro clientes do SDK falam a mesma API de mensagens; muda o
cliente, a autenticação e o nome do modelo."""
import time

from nuvem.contrato import Chamada, Resposta


class Claude:
    def __init__(self, cliente, modelo):
        self.cliente, self.modelo = cliente, modelo

    def conversa(self, instrucao, mensagens, ferramentas=(),
                 max_tokens=300):
        inicio = time.time()
        opcoes = {}
        if ferramentas:
            opcoes["tools"] = [{"name": f.nome,
                                "description": f.descricao,
                                "input_schema": f.parametros}
                               for f in ferramentas]
        r = self.cliente.messages.create(
            model=self.modelo, max_tokens=max_tokens,
            system=instrucao, messages=mensagens, **opcoes)
        texto = "".join(b.text for b in r.content
                        if b.type == "text")
        chamadas = [Chamada(b.name, b.input, b.id)
                    for b in r.content
                    if b.type == "tool_use"]
        return Resposta(texto, chamadas, r.usage.input_tokens,
                        r.usage.output_tokens,
                        time.time() - inicio)


def na_anthropic(modelo="claude-haiku-5-5"):
    from anthropic import Anthropic   # lê ANTHROPIC_API_KEY
    return Claude(Anthropic(), modelo)


def no_bedrock(regiao, modelo="anthropic.claude-haiku-5-5"):
    """A região é obrigatória: a do contrato com a AWS, onde
    o modelo está habilitado na conta do clube."""
    from anthropic import AnthropicBedrockMantle  # IAM
    return Claude(AnthropicBedrockMantle(aws_region=regiao),
                  modelo)


def no_vertex(projeto, regiao, modelo="claude-haiku-5-5"):
    """O projeto e a região do Google Cloud do clube; a conta
    vem das credenciais padrão (gcloud auth)."""
    from anthropic import AnthropicVertex
    return Claude(AnthropicVertex(project_id=projeto,
                                  region=regiao), modelo)


def no_foundry(recurso, modelo="claude-haiku-5-5"):
    """O recurso do Azure AI Foundry; a chave em
    ANTHROPIC_FOUNDRY_API_KEY (ou um azure_ad_token_provider,
    para entrar com a identidade do Azure)."""
    from anthropic import AnthropicFoundry
    return Claude(AnthropicFoundry(resource=recurso), modelo)
