"""A pergunta do Seu Benedito, rastreada duas vezes: com o
servidor de modelo livre e com as quatro vagas ocupadas por
outros pedidos, como numa noite de sábado. O reaproveitamento
de prefixo fica desligado: as duas rodadas leem igual."""
import secrets
import threading

import httpx

from assistente import resposta, rota
from assistente.llm import SEM_PENSAR, URL
from assistente.rastro import TRECHOS, cascata, trecho
from assistente.recupera import Busca

busca = Busca()
PERGUNTA = "meu neto entra comigo pela carteirinha?"


def chama(sistema, texto, **extra):
    """Um pedido ao modelo; devolve o texto e os tempos que o
    próprio servidor mediu."""
    corpo = {"model": "local", "temperature": 0,
             "cache_prompt": False, **SEM_PENSAR, **extra,
             "messages": [
                 {"role": "system", "content": sistema},
                 {"role": "user", "content": texto}]}
    r = httpx.post(URL + "/chat/completions", json=corpo,
                   timeout=300).json()
    return r["choices"][0]["message"]["content"], r["timings"]


def por_dentro(pai, tempos):
    """Três trechos filhos, com os tempos do servidor: o que
    sobra antes da leitura é espera por uma vaga."""
    escreve = tempos["predicted_ms"] / 1000
    le = tempos["prompt_ms"] / 1000
    fim = pai["fim"]
    for nome, inicio, termino in [
            ("espera", pai["inicio"], fim - escreve - le),
            ("leitura", fim - escreve - le, fim - escreve),
            ("escrita", fim - escreve, fim)]:
        TRECHOS.append({"rastro": pai["rastro"],
                        "pai": pai["id"], "nome": nome,
                        "id": secrets.token_hex(8),
                        "inicio": inicio, "fim": termino})


def atende(pergunta):
    with trecho("mensagem") as raiz:
        with trecho("roteador") as t:
            _, tempos = chama(rota.INSTRUCAO, pergunta,
                              max_tokens=20,
                              response_format=rota.FORMATO)
        por_dentro(t, tempos)
        with trecho("busca"):
            ids = busca.vetor(pergunta)[:5]
            achados = [busca.por_id[i] for i in ids]
        with trecho("modelo") as t:
            textos = resposta.trechos(achados)
            pedido = (f"Trechos:\n\n{textos}\n\n"
                      f"Pergunta: {pergunta}")
            _, tempos = chama(resposta.SISTEMA, pedido,
                              max_tokens=150)
        por_dentro(t, tempos)
    return raiz["rastro"]


def ocupa():
    """Um pedido longo, que segura uma vaga do servidor."""
    chama("Você é um historiador.", "Conte a história do "
          "futebol paraense em detalhes.", max_tokens=200)


for nome, outros in [("servidor livre", 0),
                     ("quatro vagas ocupadas", 4)]:
    linhas = [threading.Thread(target=ocupa)
              for _ in range(outros)]
    for t in linhas:
        t.start()
    rastro = atende(PERGUNTA)
    for t in linhas:
        t.join()
    print(f"=== {nome}")
    cascata([t for t in TRECHOS if t["rastro"] == rastro])
