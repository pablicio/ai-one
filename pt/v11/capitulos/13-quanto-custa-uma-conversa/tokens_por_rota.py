"""Quantos tokens cada mensagem gasta, somando todas as
chamadas ao modelo que ela faz: o roteador, a resposta com
fonte ou as voltas do agente. Um contador embrulha o cliente
do modelo."""
import json
from collections import defaultdict

from assistente import agente, resposta, rota
from assistente.atendimento import FERRAMENTAS, NO_AR, falso
from assistente.recupera import Busca
from dados.mensagens import mensagens
from falhas import inventou, repetiu

conta = {"lidos": 0, "escritos": 0, "chamadas": 0}


class Contado:
    """O cliente de sempre, anotando o uso de cada chamada."""
    def __init__(self, cliente):
        self.cliente = cliente
        self.chat = self
        self.completions = self

    def create(self, **pedido):
        r = self.cliente.chat.completions.create(**pedido)
        conta["lidos"] += r.usage.prompt_tokens
        conta["escritos"] += r.usage.completion_tokens
        conta["chamadas"] += 1
        return r


for modulo in (agente, resposta, rota):
    original = modulo.cliente
    modulo.cliente = lambda o=original: Contado(o())

busca, por_rota = Busca(), defaultdict(list)
for m in mensagens()[:40]:
    conta.update(lidos=0, escritos=0, chamadas=0)
    caminho = rota.roteia(m["texto"])
    if caminho == "fixo":
        achados = [busca.por_id[i]
                   for i in busca.vetor(m["texto"])[:5]]
        resposta.responde(m["texto"], achados)
    elif caminho == "agente":
        pedido = [{"role": "system", "content": NO_AR},
                  {"role": "user", "content": m["texto"]}]
        agente.agente(pedido, FERRAMENTAS, executor=falso,
                      guardas=[repetiu, inventou])
    por_rota[caminho].append(dict(conta))

print("rota    mensagens  chamadas  lidos  escritos (média)")
for caminho, lista in sorted(por_rota.items()):
    n = len(lista)
    media = {k: sum(x[k] for x in lista) / n for k in conta}
    print(f"{caminho:7s} {n:9d} {media['chamadas']:9.1f} "
          f"{media['lidos']:6.0f} {media['escritos']:9.0f}")
with open("tokens.json", "w", encoding="utf-8") as f:
    json.dump(por_rota, f)
