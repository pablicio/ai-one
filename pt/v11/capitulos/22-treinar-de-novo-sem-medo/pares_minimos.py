"""A correção mínima: a Kelly não reescreve o rascunho, só
tira o que está errado. Cada par vira o mesmo rascunho com e
sem os emojis: a única diferença que o treino pode
aprender."""
import json
import re

from tom import EMOJI

with open("pares_marco.json", encoding="utf-8") as f:
    marco = json.load(f)
pares = []
for q, _, rascunho in marco:
    sem_emoji = EMOJI.sub("", rascunho)
    limpo = re.sub(r"\s+", " ", sem_emoji).strip()
    pares.append((q, limpo, rascunho))
with open("pares_minimo.json", "w", encoding="utf-8") as f:
    json.dump(pares, f, ensure_ascii=False, indent=1)
print(f"{len(pares)} pares mínimos; o primeiro:")
print(f"  escolhida: {pares[0][1]}")
print(f"  rejeitada: {EMOJI.sub('<emoji>', pares[0][2])}")
