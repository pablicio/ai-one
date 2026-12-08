"""O adaptador do servidor do clube (llama.cpp, a API no
formato da OpenAI). É contra ele que os testes rodam de
verdade; os das nuvens usam o mesmo contrato."""
import json
import time

from openai import OpenAI

from nuvem.contrato import Chamada, Resposta


def em_funcoes(ferramentas):
    """O formato do clube no formato da OpenAI."""
    return [{"type": "function",
             "function": {"name": f.nome,
                          "description": f.descricao,
                          "parameters": f.parametros}}
            for f in ferramentas]


class Local:
    def __init__(self, url="http://llm:8080/v1"):
        self.cliente = OpenAI(base_url=url, api_key="local")

    def conversa(self, instrucao, mensagens, ferramentas=(),
                 max_tokens=300):
        inicio = time.time()
        opcoes = {"tools": em_funcoes(ferramentas)} \
            if ferramentas else {}
        r = self.cliente.chat.completions.create(
            model="local", max_tokens=max_tokens,
            temperature=0, **opcoes,
            messages=[{"role": "system",
                       "content": instrucao}, *mensagens],
            extra_body={"chat_template_kwargs":
                        {"enable_thinking": False}})
        m = r.choices[0].message
        chamadas = [Chamada(c.function.name,
                            json.loads(c.function.arguments),
                            c.id)
                    for c in m.tool_calls or []]
        return Resposta(m.content or "", chamadas,
                        r.usage.prompt_tokens,
                        r.usage.completion_tokens,
                        time.time() - inicio)
