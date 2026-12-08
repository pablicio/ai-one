import json

from assistente.resposta import NAO_SEI
from dados.notas_lancamento import ERRADAS_AGENTE
from dados.notas_raimunda import NOTAS

gravadas = json.load(open("respostas.json", encoding="utf-8"))
linhas = json.load(open("lancamento.json", encoding="utf-8"))


def recusou(texto):
    return NAO_SEI[:14] in texto        # "Não encontrei "


def conta(casos):
    """casos: (nota, encaminhada). Devolve as duas frações."""
    enc = sum(e for _, e in casos) / len(casos)
    erra = sum(n == "errada" and not e for n, e in casos)
    return enc, erra / len(casos)


antes = [(NOTAS[i], recusou(gravadas[i]["texto"]))
         for i in sorted(NOTAS)]
agora = []
for linha in linhas:
    i, rota = linha["id"], linha["rota"]
    if rota == "agente":
        nota = "errada" if i in ERRADAS_AGENTE else "certa"
    else:
        nota = NOTAS[i]
    agora.append((nota, rota == "pessoa"
                  or recusou(linha["texto"])))

print("                      encaminha   erra")
for nome, casos in [("só o caminho fixo", antes),
                    ("o assistente completo", agora)]:
    enc, erra = conta(casos)
    print(f"{nome:22s} {enc:8.0%} {erra:6.0%}")

agente = [linha["id"] for linha in linhas
          if linha["rota"] == "agente"]
antes_erradas = {i for i in agente if NOTAS[i] == "errada"}
agora_erradas = ERRADAS_AGENTE & set(agente)
consertou = sorted(antes_erradas - agora_erradas)
quebrou = sorted(agora_erradas - antes_erradas)
print(f"\nperguntas no agente: {len(agente)}")
print(f"  erradas antes: {len(antes_erradas)}; "
      f"agora: {len(agora_erradas)}")
print(f"  consertadas: {consertou}")
print(f"  quebradas:   {quebrou}")
enc, erra = conta(agora)
cumpre = erra <= 0.02 and enc < 0.5
print(f"\ncondição (erra até 2%, encaminha menos da metade): "
      f"{'cumpre' if cumpre else 'não cumpre'}")
