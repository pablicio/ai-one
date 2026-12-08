import json
import re
from collections import Counter
from pathlib import Path

from assistente.llm import imprime
from dados.mensagens import INICIOS, mensagens
from dados.treino_rotas import GIRIA


def molde(texto):
    """A mensagem sem o cumprimento, a caixa, o '?' e o número
    do sócio: o molde de onde o gerador a tirou."""
    texto = texto.lower().replace("?", "")
    for inicio in sorted(filter(None, INICIOS), key=len,
                         reverse=True):
        if texto.startswith(inicio):
            texto = texto[len(inicio):]
    return re.sub(r"\d{6}", "{n}", texto).strip()


lote = mensagens()
previstas = json.loads(Path("rotas_4b.json").read_text())
pares = list(zip(lote, previstas))
erros = Counter((molde(m["texto"]), m["rota"], p)
                for m, p in pares if p != m["rota"])
print("os erros do roteador do capítulo 24, por molde:")
for (texto, certa, prevista), n in erros.most_common():
    imprime(f"{n}x [{certa} -> {prevista}] {texto}")

giria = [bool(GIRIA.search(m["texto"])) for m in lote]
errou = [p != m["rota"] for m, p in pares]
com = sum(e for e, g in zip(errou, giria) if g)
sem = sum(e for e, g in zip(errou, giria) if not g)
print(f"\nerro com gíria ou áudio: {com}/{giria.count(True)}")
print(f"erro sem:                {sem}/{giria.count(False)}")
