import httpx

FRASES = ["Que horas abre o portão do Ninho?",
          "Égua, dá pra levar a mana no clássico?",
          "What time do the stadium gates open?",
          "Sócio remido tem direito a acompanhante."]
for frase in FRASES:
    pedido = {"content": frase, "with_pieces": True}
    r = httpx.post("http://llm:8080/tokenize", json=pedido)
    pedacos = [t["piece"] for t in r.json()["tokens"]]
    palavras = len(frase.split())
    print(f"{len(pedacos)} tokens, {palavras} palavras:")
    print("  " + "|".join(pedacos))
