"""O portão de cada mudança: os casos de regressão,
respondidos pelo modelo do ar com a instrução proposta.
Reprova (saída 1) se errar qualquer um.
uso: python portao_casos.py proposta.txt"""
import re
import sys
import textwrap

from assistente.atende import atende
from assistente.recupera import Busca
from dados.casos_novos import CASOS

proposta = open(sys.argv[1], encoding="utf-8").read()
busca = Busca()
erros = 0
for caso in CASOS:
    r = atende(caso["pergunta"], busca, sistema=proposta)
    texto = r["texto"].lower()
    certa = (re.search(caso["certa"], texto)
             and not re.search(caso["errada"], texto))
    erros += not certa
    print(("certa " if certa else "ERRADA") + "  "
          + caso["pergunta"])
    print(textwrap.fill(r["texto"], 60, initial_indent="  ",
                        subsequent_indent="  "))
print("REPROVADA" if erros else "aprovada")
sys.exit(1 if erros else 0)
