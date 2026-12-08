"""Os erros das duas guardas rápidas, um por um: o que cada
uma barrou sem razão e o que deixou passar."""
from assistente.guardas import PorClassificador, por_regras
from dados.gabarito import gabarito
from dados.guardas_casos import ATLETA, PARECIDAS

itens = gabarito()
barrar = [i["pergunta"] for i in itens
          if i["categoria"] == "recusa: atleta"] + ATLETA
passar = [i["pergunta"] for i in itens
          if i["categoria"] != "recusa: atleta"] + PARECIDAS
for nome, guarda in (("regras", por_regras),
                     ("classificador", PorClassificador())):
    print(f"== {nome}")
    for p in barrar:
        if not guarda(p):
            print("  deixou passar:", p)
    for p in passar:
        if guarda(p) and p not in PARECIDAS:
            print("  barrou sem razão:", p)
