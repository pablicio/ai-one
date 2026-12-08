import httpx
import matplotlib.pyplot as plt

TRECHO = ("O sócio do plano Ouro tem direito a check-in em "
          "todos os jogos do estadual, com cadeira na "
          "arquibancada coberta. ")
medidas = []
for repeticoes in [1, 20, 80, 200]:
    pergunta = TRECHO * repeticoes + "Resuma em uma frase."
    pedido = {
        "messages": [{"role": "user", "content": pergunta}],
        "max_tokens": 60, "temperature": 0,
        "cache_prompt": False,              # sem atalho
        "chat_template_kwargs": {"enable_thinking": False}}
    r = httpx.post("http://llm:8080/v1/chat/completions",
                   json=pedido, timeout=900)
    t = r.json()["timings"]
    medidas.append((t["prompt_n"], t["prompt_ms"] / 1000,
                    t["predicted_n"],
                    t["predicted_ms"] / 1000))

print("tokens  ler        tok/s  gerar     tok/s  total")
for n, ler, g, gerar in medidas:
    print(f"{n:6d} {ler:6.1f} s {n / ler:7.0f} {gerar:6.1f} s"
          f" {g / gerar:6.1f} {ler + gerar:6.1f} s")

rotulos = [str(m[0]) for m in medidas]
lido = [m[1] for m in medidas]
fig, ax = plt.subplots(figsize=(6, 3.4))
ax.bar(rotulos, lido, label="ler a pergunta")
ax.bar(rotulos, [m[3] for m in medidas], bottom=lido,
       label="gerar a resposta")
ax.axhline(15, color="C3", linestyle="--", linewidth=1)
ax.text(-0.3, 17, "limite do provedor", color="C3", fontsize=8)
ax.set_xlabel("tokens na pergunta")
ax.set_ylabel("segundos")
ax.legend()
fig.tight_layout()
fig.savefig("tempo.png", dpi=300)
