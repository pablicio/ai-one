"""As mensagens de sistema do assistente, em arquivos com
número de versão."""
from pathlib import Path

PASTA = Path(__file__).parent.parent / "prompts"


def sistema(versao):
    """O texto da versão pedida, com a ficha no lugar."""
    if versao == 1:
        return None              # a versão 1 não tem sistema
    arquivo = PASTA / f"sistema-{versao}.txt"
    texto = arquivo.read_text("utf-8")
    ficha = (PASTA / "ficha.txt").read_text("utf-8")
    return texto.replace("{ficha}", ficha.strip()).strip()
