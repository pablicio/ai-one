"""Três carimbos para a mesma mensagem: a soma das letras, a
soma com um segredo e o HMAC. Quem vê uma mensagem carimbada
consegue forjar outra?"""
import hashlib
import hmac

original = '{"de": "+55 91 927920620", "texto": "meu plano?"}'
forjada = original.replace("927920620", "931431156")


def soma(texto):
    """O carimbo 1: a soma dos bytes, nos três últimos
    algarismos."""
    return sum(texto.encode()) % 1000


SEGREDO = 417          # o carimbo 2 soma um número secreto


def com_segredo(texto):
    return (soma(texto) + SEGREDO) % 1000


print("carimbo 1, a soma:")
print("  original", soma(original), " forjada", soma(forjada))
print("  quem forja recalcula; o carimbo não prova nada")

print("carimbo 2, a soma com segredo:")
visto = com_segredo(original)          # o que o atacante vê
descoberto = (visto - soma(original)) % 1000
print(f"  visto {visto}; segredo descoberto: {descoberto}")
falso = (soma(forjada) + descoberto) % 1000
print(f"  forjada carimbada {falso}; confere?",
      falso == com_segredo(forjada))

print("carimbo 3, o HMAC-SHA256 (16 primeiros algarismos):")
chave = b"segredo-de-teste"
for nome, texto in [("original", original),
                    ("forjada", forjada)]:
    h = hmac.new(chave, texto.encode(), hashlib.sha256)
    print(f"  {nome:8s} {h.hexdigest()[:16]}")
