import re

from transformers import AutoTokenizer

from assistente.modelos import pasta
from assistente.pedacos import extrai, limpa, por_artigo, todos

ARQUIVO = "regulamento_2026.pdf"
tok = AutoTokenizer.from_pretrained(pasta("Qwen/Qwen3.5-0.8B"))
cru = extrai(ARQUIVO)
inicio = re.search(r"Art\.\s+19\.", cru).start()
print("O PDF como sai do pypdf (o começo de cada linha):")
for linha in cru[inicio:].splitlines()[:4]:
    print(repr(linha[:56]))


def fixos(texto, tamanho=500, sobra=0):
    """Pedaços de tamanho fixo, em caracteres."""
    passo = tamanho - sobra
    return [texto[i:i + tamanho]
            for i in range(0, len(texto), passo)]


texto = " ".join(limpa(cru))
artigos = [p["texto"] for p in por_artigo(ARQUIVO)]
estrategias = {"500 caracteres": fixos(texto),
               "500, sobra de 150": fixos(texto, sobra=150),
               "um por artigo": artigos}
print("\nestratégia         pedaços  tokens: média  máx."
      "  completos")
for nome, pedacos in estrategias.items():
    n = [len(tok(p)["input_ids"]) for p in pedacos]
    completos = sum(any(a in p for p in pedacos)
                   for a in artigos)
    media = sum(n) / len(n)
    print(f"{nome:18s} {len(pedacos):7d} {media:14.0f}"
          f" {max(n):5d} {completos:7d}/{len(artigos)}")

lista = todos()
print(f"\n{len(lista)} pedaços nos quatro documentos. "
      "O art. 19:")
p = next(p for p in lista
         if p["id"] == "regulamento-2026-art19")
for campo, valor in p.items():
    print(f"  {campo:10s} {valor}"[:63])
