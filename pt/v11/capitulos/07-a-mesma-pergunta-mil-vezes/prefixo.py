"""O cache do próprio servidor de modelo: o começo de um
pedido que ele já leu não precisa ser lido de novo. O servidor
conta quantos tokens leu e quantos reaproveitou."""
import httpx

from assistente import resposta
from assistente.llm import SEM_PENSAR, URL
from assistente.recupera import Busca

busca = Busca()


def pede(pergunta, reaproveitar):
    achados = [busca.por_id[i]
               for i in busca.vetor(pergunta)[:5]]
    pedido = (f"Trechos:\n\n{resposta.trechos(achados)}\n\n"
              f"Pergunta: {pergunta}")
    mensagens = [{"role": "system",
                  "content": resposta.SISTEMA},
                 {"role": "user", "content": pedido}]
    corpo = {"model": "local", "temperature": 0,
             "max_tokens": 1, "cache_prompt": reaproveitar,
             "messages": mensagens, **SEM_PENSAR}
    r = httpx.post(URL + "/chat/completions", json=corpo,
                   timeout=120)
    t = r.json()["timings"]
    return t["prompt_n"], t["cache_n"], t["prompt_ms"] / 1000


pergunta = "meu neto entra comigo pela carteirinha?"
casos = [("pedido novo", pergunta, False),
         ("o mesmo pedido", pergunta, True),
         ("outra pergunta", "pode levar bandeira grande?",
          True)]
print("pedido          lidos  reaproveitados  segundos")
for nome, texto, reaproveitar in casos:
    lidos, guardados, s = pede(texto, reaproveitar)
    print(f"{nome:15s} {lidos:5d} {guardados:15d} {s:9.2f}")
