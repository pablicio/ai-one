"""Cinco pares de perguntas e o cosseno entre elas, no modelo
de embedding do volume 10. Quais devem dividir a resposta?"""
from assistente.vetores import Embedding

PARES = [
    ("que horas abre o portão do Ninho?",
     "que horas abrem os portões do ninho"),
    ("guarda-chuva entra?",
     "posso levar sombrinha pro jogo?"),
    ("que horas abre o portão do Ninho?",
     "qual o horário do clássico?"),
    ("quanto custa o plano ouro?",
     "quanto custa o plano prata?"),
    ("o portão 3 abre que horas?",
     "o portão 7 abre que horas?"),
]
emb = Embedding("e5-small")
for a, b in PARES:
    va, vb = emb.perguntas([a, b])
    print(f"{float(va @ vb):.3f}  {a}")
    print(f"       {b}")
