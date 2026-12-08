"""Os pares de março: para cada pergunta de treino, o rascunho
que o modelo de tom do volume 10 escreveu (a rejeitada) e a
resposta da Dona Raimunda (a escolhida). Só entram os
rascunhos que a Kelly corrigiu: os que têm emoji."""
import json
import textwrap

from peft import PeftModel

from tom import EMOJI, base, com_emoji, gera, separa

treino, _, _ = separa()
modelo = PeftModel.from_pretrained(base(), "adaptador_tom")
modelo.eval()
pares = []
for q, boa, _ in treino:
    rascunho = gera(modelo, q)
    if com_emoji([rascunho]):
        pares.append((q, boa, rascunho))
with open("pares_marco.json", "w", encoding="utf-8") as f:
    json.dump(pares, f, ensure_ascii=False, indent=1)
print(f"rascunhos do modelo de tom: {len(treino)}; "
      f"com emoji, corrigidos: {len(pares)}")
q, boa, rascunho = pares[0]
rascunho = EMOJI.sub("<emoji>", rascunho)   # para o papel
for rotulo, texto in (("pergunta", q), ("rascunho", rascunho),
                      ("escolhida", boa)):
    print(textwrap.fill(texto, 60,
                        initial_indent=f"{rotulo}: ",
                        subsequent_indent="  "))
