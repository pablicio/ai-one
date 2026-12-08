import time

from assistente.agente import agente
from assistente.llm import imprime, responde

REGRAS = """Você atende os sócios da Garça Real. Preços dos
ingressos avulsos no Campeonato Paraense: setor A R$ 100,00;
setores B1 e B2 R$ 60,00; setores C e D R$ 40,00. Na Série C e
na Copa do Brasil, 20% a mais. Meia-entrada: metade do preço.
Sócio em dia: até 4 ingressos com 30% de desconto, fora o setor
D. Caravana de 20 ou mais no mesmo setor: 15% de desconto e
R$ 2,00 de taxa por ingresso; os descontos não se acumulam.
Responda com o valor total, em uma frase."""
CONTAS = [
    ("Somos uma caravana de 30 no setor C. Quanto fica tudo?",
     "1.080,00"),
    ("Sou sócio. Quanto pago em 4 ingressos do B1?", "168,00"),
    ("Sou sócio, quero 3 do setor A na Copa do Brasil. Total?",
     "252,00"),
    ("Quanto custam 2 meias do setor C?", "40,00"),
    ("Caravana de 25 no setor B2, jogo da Série C. Total?",
     "1.580,00"),
    ("Somos 40 de caravana no setor C. Quanto pagamos?",
     "1.440,00"),
    ("Sócio, 6 ingressos do setor C no estadual. Quanto fica?",
     "192,00"),
]


def certo(texto, valor):
    limpo = texto.replace(" ", "").replace("R$", "")
    return valor in limpo or valor.replace(".", "") in limpo


for modo in ("de cabeça", "com ferramenta"):
    acertos, inicio = 0, time.time()
    for pergunta, valor in CONTAS:
        msgs = [{"role": "system", "content": REGRAS},
                {"role": "user", "content": pergunta}]
        if modo == "de cabeça":
            texto, _ = responde(msgs, temperature=0,
                                max_tokens=150)
        else:
            texto, rastro = agente(msgs, ["calcula_ingresso"],
                                   max_passos=3)
        acertos += certo(texto, valor)
    s = (time.time() - inicio) / len(CONTAS)
    print(f"{modo:15s} {acertos}/{len(CONTAS)} certas, "
          f"{s:.1f} s por pergunta")

print("\nA caravana de 30, com a ferramenta:")
msgs = [{"role": "system", "content": REGRAS},
        {"role": "user", "content": CONTAS[0][0]}]
texto, rastro = agente(msgs, ["calcula_ingresso"],
                       max_passos=3)
for passo, nome, args, resultado in rastro:
    print(f"  passo {passo}: {nome}")
    print(f"    argumentos: {args}")
    for chave, valor in resultado.items():
        print(f"    {chave}: {valor}")
imprime("  " + texto)
