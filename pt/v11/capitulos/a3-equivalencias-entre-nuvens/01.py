r = cliente.messages.create(
    model=modelo, max_tokens=300, system=instrucao,
    messages=[{"role": "user", "content": pergunta}])
texto = "".join(b.text for b in r.content if b.type == "text")
