from assistente.llm import imprime, responde

pergunta = (
    "Em duas frases: o que é o Esporte Clube Garça Real?"
)
texto, segundos = responde(
    [{"role": "user", "content": pergunta}],
    temperature=0,
    max_tokens=120,
)
imprime(texto)
print(f"({segundos:.1f} s)")
