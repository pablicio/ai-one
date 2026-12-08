"""Trava as dependências: para cada roda baixada em rodas/,
uma linha nome==versão com o SHA-256 do arquivo. Com
--require-hashes, o pip recusa qualquer arquivo diferente."""
import hashlib
from pathlib import Path

linhas = []
for roda in sorted(Path("rodas").glob("*.whl")):
    nome, versao = roda.name.split("-")[:2]
    resumo = hashlib.sha256(roda.read_bytes()).hexdigest()
    linhas.append(f"{nome}=={versao} --hash=sha256:{resumo}")
Path("travado.txt").write_text("\n".join(linhas) + "\n")
print(f"{len(linhas)} rodas travadas; a primeira:")
print(linhas[0][:60])
print(f"  {linhas[0][60:]}")
