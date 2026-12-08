from assistente.llm import imprime, responde

BENEDITO = ("Sou sócio remido do Esporte Clube Garça Real "
            "desde 1971. Meu neto de 9 anos pode entrar "
            "comigo no clássico de domingo pela minha "
            "carteirinha?")

if __name__ == "__main__":
    texto, segundos = responde(
        [{"role": "user", "content": BENEDITO}],
        temperature=0, max_tokens=200)
    imprime(texto)
    print(f"\n({segundos:.0f} s)")
