from transformers import CLIPTokenizer

from capivara.pronto import pasta

tok = CLIPTokenizer.from_pretrained(pasta(),
                                    subfolder="tokenizer")
for frase in ["a pixel art sword", "uma espada em pixel art",
              "fundo branco", "white background"]:
    pedacos = tok.tokenize(frase)
    print(f"{frase!r}: {len(pedacos)} pedaços")
    print("   ", " | ".join(p.replace("</w>", "_")
                            for p in pedacos))
