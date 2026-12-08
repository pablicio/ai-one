"""O cliente do servidor de modelo. O llama.cpp fala a mesma
língua da API de conversa da OpenAI, e a biblioteca dela serve
para os dois."""
import os
import textwrap
import time

from openai import OpenAI

URL = os.environ.get("LLM_URL", "http://llm:8080/v1")


def cliente():
    return OpenAI(base_url=URL, api_key="local")   # sem chave


def responde(mensagens, pensar=False, **opcoes):
    """Manda as mensagens; devolve o texto e os segundos."""
    inicio = time.time()
    r = cliente().chat.completions.create(
        model="local", messages=mensagens, **opcoes,
        extra_body={"chat_template_kwargs":
                    {"enable_thinking": pensar}})
    return r.choices[0].message.content, time.time() - inicio


def imprime(texto, largura=63):
    """Mostra a resposta quebrada na largura da página."""
    for linha in texto.splitlines():
        recuo = " " * (len(linha) - len(linha.lstrip(" *-")))
        quebrada = textwrap.fill(linha, largura,
                                 subsequent_indent=recuo)
        print(quebrada if linha.strip() else "")


# o extra_body de uma chamada sem o modo de raciocínio
SEM_PENSAR = {"chat_template_kwargs": {"enable_thinking":
                                       False}}
