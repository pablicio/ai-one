import math

import matplotlib.pyplot as plt

from assistente.llm import cliente
from pergunta import BENEDITO

r = cliente().chat.completions.create(
    model="local", temperature=0, max_tokens=2,
    logprobs=True, top_logprobs=8,
    messages=[{"role": "user", "content": BENEDITO}],
    extra_body={"chat_template_kwargs":
                {"enable_thinking": False}})
for posicao in r.choices[0].logprobs.content:
    print(f"depois de: ... escolhida: {posicao.token!r}")
    for alt in posicao.top_logprobs:
        p = math.exp(alt.logprob)       # desfaz o logaritmo
        print(f"   {alt.token!r:14s} {p:6.1%}")

primeira = r.choices[0].logprobs.content[0].top_logprobs
fig, ax = plt.subplots(figsize=(6, 3))
ax.barh([a.token.strip() or "␣" for a in primeira][::-1],
        [math.exp(a.logprob) for a in primeira][::-1])
ax.set_xlabel("probabilidade da primeira palavra")
fig.tight_layout()
fig.savefig("primeira_palavra.png", dpi=300)
