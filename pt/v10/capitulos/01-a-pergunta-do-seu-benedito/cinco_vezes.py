from assistente.llm import responde
from pergunta import BENEDITO

for semente in range(1, 6):
    pergunta = [{"role": "user", "content": BENEDITO}]
    texto, _ = responde(pergunta, temperature=0.8,
                        seed=semente, max_tokens=40)
    frase = texto.replace("*", "").split(".")[0].split("!")[0]
    if len(frase) > 48:
        frase = frase[:47] + "…"
    print(f"semente {semente}: {frase}")
