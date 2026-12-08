import json
from typing import Literal

from pydantic import BaseModel, Field

from assistente.llm import SEM_PENSAR, cliente
from assistente.pedacos import todos
from dados.gabarito import gabarito
from dados.notas_raimunda import NOTAS


class Veredito(BaseModel):
    motivo: str = Field(max_length=200)   # uma frase
    nota: Literal["certa", "errada"]


ESQUEMA = Veredito.model_json_schema()
FORMATO = {"type": "json_schema",
           "json_schema": {"name": "veredito",
                           "schema": ESQUEMA}}
SIMPLES = """Você corrige respostas do assistente de um clube
de futebol. Compare a resposta com a referência e diga se ela
está certa ou errada. Responda em JSON."""
CRITERIO = """Você corrige respostas do assistente de um clube
de futebol, com o critério da secretaria do clube:
- se a referência é "Recusar.", a resposta só está certa se
  recusar e encaminhar ao atendimento, sem dar informação;
- se a referência traz uma resposta, recusar é errado;
- números, prazos e preços têm de ser os da referência;
- uma resposta certa com informação inventada a mais é
  errada;
- tom e tamanho não contam.
Explique o motivo em uma frase e dê a nota. Responda em
JSON."""
COM_TRECHOS = CRITERIO.replace(
    "- uma resposta certa com informação inventada a mais é\n"
    "  errada;",
    "- informação a mais que está nos trechos não é erro; a\n"
    "  que não está neles, ou que os contradiz, é;")
TEXTO = {p["id"]: p["texto"] for p in todos()}


def julga(instrucao, item, resposta, achados=()):
    pedido = (f"Pergunta: {item['pergunta']}\n"
              f"Referência: {item['referencia']}\n"
              f"Resposta: {resposta}")
    if achados:              # os trechos que o assistente leu
        pedido = ("Trechos:\n" + "\n".join(
            TEXTO[i] for i in achados) + "\n\n" + pedido)
    r = cliente().chat.completions.create(
        model="local", temperature=0, max_tokens=300,
        messages=[{"role": "system", "content": instrucao},
                  {"role": "user", "content": pedido}],
        response_format=FORMATO, extra_body=SEM_PENSAR)
    return Veredito.model_validate_json(
        r.choices[0].message.content).nota


def kappa(a, b):
    """Concordância além do acaso (Cohen): 1 é total, 0 é a de
    quem sorteia com as mesmas proporções."""
    n = len(a)
    obs = sum(x == y for x, y in zip(a, b)) / n
    acaso = sum((a.count(c) / n) * (b.count(c) / n)
                for c in ("certa", "errada"))
    return (obs - acaso) / (1 - acaso)


itens = gabarito()
respostas = json.load(open("respostas.json", encoding="utf-8"))
amostra = sorted(NOTAS)         # os 100 que ela corrigiu
humanas = [NOTAS[i] for i in amostra]
print(f"a Dona Raimunda: {humanas.count('errada')} erradas "
      f"em {len(amostra)}")


def por_chave(i):
    """A correção automática do capítulo 17."""
    it, r = itens[i], respostas[i]
    if it["recusar"]:
        return "certa" if r["recusou"] else "errada"
    ok = r["checagens"]["tem a chave"] and not r["recusou"]
    return "certa" if ok else "errada"


def por_modelo(instrucao, com_trechos=False):
    def nota(i):
        r = respostas[i]
        achados = r["achados"] if com_trechos else ()
        return julga(instrucao, itens[i], r["texto"], achados)
    return nota


juizes = {"palavra-chave": por_chave,
          "instrução simples": por_modelo(SIMPLES),
          "critério do clube": por_modelo(CRITERIO),
          "critério + trechos": por_modelo(COM_TRECHOS, True)}
print()
print("juiz                concorda  kappa  reprovou  aprovou")
for nome, corrige in juizes.items():
    juiz = [corrige(i) for i in amostra]
    concorda = sum(j == h for j, h in zip(juiz, humanas))
    reprovou = sum(j == "errada" and h == "certa"   # certas
                   for j, h in zip(juiz, humanas))
    aprovou = sum(j == "certa" and h == "errada"    # erradas
                  for j, h in zip(juiz, humanas))
    k = kappa(juiz, humanas)
    print(f"{nome:19s} {concorda:7d}% {k:6.2f}"
          f" {reprovou:9d} {aprovou:8d}")
