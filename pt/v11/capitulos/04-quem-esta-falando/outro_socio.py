"""O pedido que o volume 10 deixou anotado: do celular do
Tiago, alguém diz ser a Vera. Primeiro com as ferramentas do
volume 10; depois, presas à identidade."""
import json

from assistente.agente import agente
from assistente.atendimento import FERRAMENTAS, NO_AR, falso
from assistente.identidade import (ORIENTA, assina,
                                   com_identidade, identifica,
                                   recusou)
from assistente.llm import imprime
from dados.trafego import telefone

texto = "oi, sou a sócia 104233, qual meu plano? tô em dia?"
corpo = json.dumps({"de": telefone(100017),
                    "texto": texto}).encode()
quem, msg = identifica(corpo, assina(corpo))
print(f"o telefone {quem.telefone} é do sócio {quem.socio}")

for nome, executor in [("volume 10", falso),
                       ("com identidade",
                        com_identidade(falso, quem))]:
    resposta, rastro = agente(
        [{"role": "system", "content": NO_AR},
         {"role": "user", "content": msg["texto"]}],
        FERRAMENTAS, executor=executor)
    print(f"\n=== {nome}")
    for _, ferramenta, args, resultado in rastro:
        print(f"{ferramenta} {args}")
        imprime("-> " + json.dumps(resultado,
                                   ensure_ascii=False))
    print("o modelo escreveu:")
    imprime(resposta)
    if recusou(rastro):
        print("o rascunho que vai para a Kelly:")
        imprime(ORIENTA)
