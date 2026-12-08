"""Os adaptadores das nuvens sem a nuvem: um cliente falso
guarda o pedido e devolve uma resposta no formato de cada
plataforma. O adaptador local roda contra o servidor do
clube, de verdade."""
from types import SimpleNamespace as Obj

from nuvem.claude import Claude
from nuvem.contrato import Ferramenta
from nuvem.converse import Converse
from nuvem.local import Local

CADASTRO = Ferramenta(
    "consulta_cadastro", "Consulta o cadastro de um sócio.",
    {"type": "object", "required": ["socio"],
     "properties": {"socio": {"type": "string"}}})
PERGUNTA = [{"role": "user",
             "content": "meu check-in sumiu, sou o 104233"}]


class FalsoClaude:                  # imita client.messages
    def __init__(self):
        self.messages, self.pedido = self, None

    def create(self, **pedido):
        self.pedido = pedido
        return Obj(content=[
            Obj(type="text", text="Vou olhar o cadastro."),
            Obj(type="tool_use", name="consulta_cadastro",
                input={"socio": "104233"}, id="tu_1")],
            usage=Obj(input_tokens=210, output_tokens=31))


class FalsoBedrock:                 # imita o boto3
    def __init__(self):
        self.pedido = None

    def converse(self, **pedido):
        self.pedido = pedido
        uso = {"toolUseId": "t1", "name": "consulta_cadastro",
               "input": {"socio": "104233"}}
        return {"output": {"message": {
                    "role": "assistant",
                    "content": [{"toolUse": uso}]}},
                "usage": {"inputTokens": 198,
                          "outputTokens": 22},
                "stopReason": "tool_use"}


def test_claude_traduz_ida_e_volta():
    falso = FalsoClaude()
    r = Claude(falso, "anthropic.claude-haiku-5-5").conversa(
        "Você atende sócios.", PERGUNTA, [CADASTRO])
    ida = falso.pedido
    assert ida["system"] == "Você atende sócios."
    assert ida["tools"][0]["input_schema"]["required"] == [
        "socio"]
    assert "temperature" not in ida      # o SDK 2.x recusa
    assert r.chamadas[0].argumentos == {"socio": "104233"}
    assert (r.lidos, r.escritos) == (210, 31)


def test_converse_traduz_ida_e_volta():
    falso = FalsoBedrock()
    r = Converse(falso, "amazon.nova-lite-v1:0").conversa(
        "Você atende sócios.", PERGUNTA, [CADASTRO])
    ida = falso.pedido
    assert ida["system"] == [{"text": "Você atende sócios."}]
    primeira = ida["messages"][0]["content"][0]["text"]
    assert primeira.startswith("meu check-in")
    espec = ida["toolConfig"]["tools"][0]["toolSpec"]
    esquema = espec["inputSchema"]["json"]
    assert esquema["required"] == ["socio"]
    assert r.chamadas[0].nome == "consulta_cadastro"
    assert r.texto == ""


def test_local_de_verdade():
    r = Local().conversa("Você atende sócios do clube.",
                         PERGUNTA, [CADASTRO])
    assert r.lidos > 0 and r.escritos > 0
    assert r.chamadas and r.chamadas[0].nome == \
        "consulta_cadastro"
