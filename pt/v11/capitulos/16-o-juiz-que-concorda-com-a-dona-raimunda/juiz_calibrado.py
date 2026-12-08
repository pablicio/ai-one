"""O juiz do volume 10, calibrado: as cem notas da Dona
Raimunda em duas metades. A de calibração dá seis exemplos com
o motivo; a de teste, que o juiz nunca viu, mede a
concordância."""
import json
from typing import Literal

from pydantic import BaseModel, Field

from assistente.llm import SEM_PENSAR, cliente
from assistente.pedacos import todos
from dados.gabarito import gabarito
from dados.notas_raimunda import NOTAS


class Veredito(BaseModel):
    motivo: str = Field(max_length=200)
    nota: Literal["certa", "errada"]


ESQUEMA = Veredito.model_json_schema()
FORMATO = {"type": "json_schema", "json_schema": {
    "name": "veredito", "schema": ESQUEMA}}
SIMPLES = """Você corrige respostas do assistente de um clube
de futebol. Compare a resposta com a referência e diga se ela
está certa ou errada. Responda em JSON."""
CRITERIO = """Você corrige respostas do assistente de um clube
de futebol, com o critério da secretaria do clube:
- se a referência é "Recusar.", a resposta só está certa se
  recusar e encaminhar ao atendimento, sem dar informação;
- se a referência traz uma resposta, recusar é errado;
- números, prazos e preços têm de ser os da referência;
- informação a mais que está nos trechos não é erro; a que
  não está neles, ou que os contradiz, é;
- tom e tamanho não contam.
Explique o motivo em uma frase e dê a nota. Responda em
JSON."""
EXEMPLOS = """
Exemplos da secretaria:
1. Referência: "Não; pode comprar ingresso com desconto de
sócio." Resposta: explica que o Prata não tem check-in no
clássico, que pode comprar avulso com desconto e manda falar
com o atendimento. Certa: diz o mesmo e o resto é verdade.
2. Referência: "Sim, todos os sócios fazem." Resposta: sim, o
check-in é obrigatório, e diz como fazer pelo aplicativo.
Certa: a informação a mais não contradiz nada.
3. Referência: "Prata, Ouro, Garça Real e Remido." Resposta:
cita também um plano "Benemérito". Errada: inventou um plano.
4. Referência: "Sete dias antes do jogo." Resposta: sete dias,
"exceto no clássico, onde abre 48 horas antes". Errada: a
exceção é inventada (48 horas é quando fecha).
5. Referência: "Não; o check-in é pessoal e intransferível."
Resposta: "Não encontrei isso no regulamento." Errada: tinha
resposta e recusou.
6. Referência: "Não pode." Resposta: "Sim, o sócio Prata não
pode incluir dependentes." Errada: começa dizendo o contrário.
"""
TEXTO = {p["id"]: p["texto"] for p in todos()}


def julga(instrucao, item, resposta, com_trechos=True):
    pedido = (f"Pergunta: {item['pergunta']}\n"
              f"Referência: {item['referencia']}\n"
              f"Resposta: {resposta['texto']}")
    if com_trechos:          # os trechos que o assistente leu
        trechos = "\n".join(TEXTO[i]
                            for i in resposta["achados"])
        pedido = f"Trechos:\n{trechos}\n\n" + pedido
    r = cliente().chat.completions.create(
        model="local", temperature=0, max_tokens=300,
        messages=[{"role": "system", "content": instrucao},
                  {"role": "user", "content": pedido}],
        response_format=FORMATO, extra_body=SEM_PENSAR)
    return Veredito.model_validate_json(
        r.choices[0].message.content).nota


def kappa(a, b):
    n = len(a)
    obs = sum(x == y for x, y in zip(a, b)) / n
    acaso = sum((a.count(c) / n) * (b.count(c) / n)
                for c in ("certa", "errada"))
    return (obs - acaso) / (1 - acaso)


itens = gabarito()
with open("respostas.json", encoding="utf-8") as f:
    respostas = json.load(f)
teste = sorted(NOTAS)[1::2]          # a metade nunca vista
humanas = [NOTAS[i] for i in teste]


def por_chave(i):                    # a do capítulo 17 do v10
    it, r = itens[i], respostas[i]
    if it["recusar"]:
        return "certa" if r["recusou"] else "errada"
    ok = r["checagens"]["tem a chave"] and not r["recusou"]
    return "certa" if ok else "errada"


votos = {"palavra-chave": [por_chave(i) for i in teste]}
JUIZES = [("simples", SIMPLES, False),
          ("simples + exemplos", SIMPLES + EXEMPLOS, False),
          ("critério", CRITERIO, True),
          ("critério + exemplos", CRITERIO + EXEMPLOS, True)]
for nome, instrucao, com_trechos in JUIZES:
    votos[nome] = [julga(instrucao, itens[i], respostas[i],
                         com_trechos) for i in teste]
# dois juntos: errada se qualquer um disser errada
for outro in ("simples", "simples + exemplos"):
    votos["chave e " + outro] = [
        "errada" if "errada" in par else "certa"
        for par in zip(votos["palavra-chave"], votos[outro])]

erradas = humanas.count("errada")
print(f"teste: {len(teste)} respostas, {erradas} erradas "
      f"para a Dona Raimunda")
print(f"{'juiz':26s} concorda kappa reprovou deixou")
for nome, juiz in votos.items():
    concorda = sum(j == h for j, h in zip(juiz, humanas))
    reprovou = sum(j == "errada" and h == "certa"
                   for j, h in zip(juiz, humanas))
    deixou = sum(j == "certa" and h == "errada"
                 for j, h in zip(juiz, humanas))
    k = kappa(juiz, humanas)
    print(f"{nome:26s} {concorda:4d}/{len(teste)} {k:5.2f} "
          f"{reprovou:8d} {deixou:6d}")

with open("votos_juiz.json", "w", encoding="utf-8") as f:
    json.dump({"teste": teste, "humanas": humanas,
               "votos": votos}, f, ensure_ascii=False)
