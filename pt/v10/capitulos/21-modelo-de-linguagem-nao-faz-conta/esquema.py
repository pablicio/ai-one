import json

from assistente.ferramentas import esquemas, executa
from assistente.llm import imprime

funcao = esquemas(["calcula_ingresso"])[0]["function"]
print(f"nome: {funcao['name']}")
print(f"descrição: {funcao['description']}")
for campo, regra in funcao["parameters"]["properties"].items():
    tipo = "|".join(regra.get("enum", [])) or regra["type"]
    if "minimum" in regra:
        tipo += f" >= {regra['minimum']}"
    if "maximum" in regra:
        tipo += f", <= {regra['maximum']}"
    padrao = regra.get("default", "-")
    print(f"  {campo:10s} {tipo:30s} padrão {padrao}")
print(f"obrigatórios: {funcao['parameters']['required']}")

print("\nargumentos que chegam do modelo:")
CHEGAM = ['{"setor": "C", "quantidade": 30, "caravana": true}',
          '{"setor": "Cativa", "quantidade": 30}',
          '{"setor": "C", "quantidade": 3000}',
          '{"setor": "C", "quantidade": 30,']
for args in CHEGAM:
    print(f"  {args}")
    resultado = executa("calcula_ingresso", args)
    texto = json.dumps(resultado, ensure_ascii=False)
    imprime("    -> " + texto)
