"""Converte o roteador junto para o formato do llama.cpp
(GGUF), com o conversor da mesma versão do servidor (b12030),
e o quantiza em dois tamanhos. Imprime tamanho e impressão."""
import hashlib
import json
import os
import subprocess
from pathlib import Path

JUNTO = "/cache/ai-one-v11/roteador-junto"
CONVERSOR = Path("/cache/ai-one-v11/llama.cpp-b12030")
PASTA = Path("/cache/modelos")
F16 = PASTA / "roteador-0.6B-F16.gguf"


def impressao(arquivo):
    h = hashlib.sha256()
    with open(arquivo, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()[:12]


caminho = f"{CONVERSOR / 'gguf-py'}:{os.environ['PYTHONPATH']}"
subprocess.run(
    ["python", CONVERSOR / "convert_hf_to_gguf.py", JUNTO,
     "--outtype", "f16", "--outfile", F16],
    env={**os.environ, "PYTHONPATH": caminho},
    check=True, capture_output=True)
arquivos = [F16]
for tipo in ("Q8_0", "Q4_K_M"):
    saida = PASTA / f"roteador-0.6B-{tipo}.gguf"
    subprocess.run(["llama", "quantize", F16, saida, tipo],
                   check=True, capture_output=True)
    arquivos.append(saida)

feitos = {a.stem: {"mb": round(a.stat().st_size / 1e6),
                  "impressao": impressao(a)}
          for a in arquivos}
print("arquivo                      tamanho  impressão")
for nome, f in feitos.items():
    print(f"{nome + '.gguf':28s} {f['mb']:5d} MB  "
          f"{f['impressao']}")
with open("modelos.json", "w") as f:
    json.dump(feitos, f, indent=1)
