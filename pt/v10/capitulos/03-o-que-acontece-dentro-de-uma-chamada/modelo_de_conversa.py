import httpx

mensagens = [
    {"role": "system",
     "content": "Você atende os sócios da Garça."},
    {"role": "user", "content": "Que horas abre o portão?"},
]
r = httpx.post("http://llm:8080/apply-template", json={
    "messages": mensagens,
    "chat_template_kwargs": {"enable_thinking": False}})
print(r.json()["prompt"])
