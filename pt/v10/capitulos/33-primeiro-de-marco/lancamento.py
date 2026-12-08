"""O assistente completo na amostra da Dona Raimunda: cada
pergunta passa pelo roteador; o caminho fixo é o do gabarito;
o agente responde com os mesmos trechos e a calculadora; o que
vai para pessoa é encaminhado."""
import json
from collections import Counter
from pathlib import Path

from assistente import resposta
from assistente.agente import agente
from assistente.recupera import Busca
from assistente.rota import roteia
from dados.gabarito import gabarito
from dados.notas_raimunda import NOTAS

COM_CONTA = resposta.SISTEMA + """
Para qualquer conta de ingresso, use a ferramenta
calcula_ingresso e responda com o total que ela devolver."""
itens = gabarito()
gravadas = json.load(open("respostas.json", encoding="utf-8"))
busca = Busca()
linhas = []
for i in sorted(NOTAS):
    pergunta = itens[i]["pergunta"]
    rota = roteia(pergunta)
    texto = gravadas[i]["texto"]       # o caminho fixo
    rastro = []
    if rota == "agente":
        achados = [busca.por_id[j]
                   for j in busca.vetor(pergunta)[:5]]
        pedido = (f"Trechos:\n\n{resposta.trechos(achados)}"
                  f"\n\nPergunta: {pergunta}")
        texto, rastro = agente(
            [{"role": "system", "content": COM_CONTA},
             {"role": "user", "content": pedido}],
            ["calcula_ingresso"], max_passos=3)
    linhas.append({"id": i, "rota": rota, "texto": texto,
                   "antes": NOTAS[i],
                   "ferramentas": [r[1] for r in rastro]})

Path("lancamento.json").write_text(json.dumps(
    linhas, ensure_ascii=False, indent=1), encoding="utf-8")
rotas = Counter(linha["rota"] for linha in linhas)
print("rotas da amostra:", dict(rotas))
usou = sum(bool(linha["ferramentas"]) for linha in linhas)
print(f"respostas que chamaram a calculadora: {usou}")
print("respostas gravadas em lancamento.json, para ler")
