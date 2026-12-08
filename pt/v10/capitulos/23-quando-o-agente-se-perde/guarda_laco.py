"""A guarda do laço contra um agente que repete a mesma
consulta, como o do rival: a ferramenta nunca acha o sócio, e o
modelo pede sempre a mesma coisa."""
from falhas import repetiu

nome, args = "consulta_socio", '{"socio": 104417}'
rastro = []
for passo in range(1, 32):              # as 31 consultas
    motivo = repetiu(nome, args, rastro, [])
    if motivo:
        print(f"passo {passo}: a guarda para o agente")
        print(f"  [para uma pessoa: {motivo}]")
        break
    resultado = {"erro": "sócio não encontrado"}
    rastro.append((passo, nome, args, resultado))
    print(f"passo {passo}: {nome} {args}")
    print(f"  -> {resultado}")
print(f"{len(rastro)} consultas feitas, em vez de 31")
