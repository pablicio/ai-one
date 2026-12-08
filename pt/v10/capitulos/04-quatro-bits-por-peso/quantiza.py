import csv
import io
import os
import re
import subprocess

from dados import estatuto, guia, regulamento

BASE = "/cache/modelos/Qwen3.5-0.8B-BF16.gguf"
TIPOS = ["Q8_0", "Q4_K_M", "Q2_K"]


def llama(*args):
    r = subprocess.run(["llama", *args], capture_output=True,
                       text=True)
    return r.stdout, r.stdout + r.stderr  # tabela; log


def velocidades(arquivo):
    """Tokens por segundo para ler 256 e para gerar 32."""
    saida, _ = llama("bench", "-m", arquivo, "-t", "8",
                     "-p", "256", "-n", "32", "-r", "2",
                     "-o", "csv")
    linhas = list(csv.DictReader(io.StringIO(saida)))
    ler = [float(l["avg_ts"]) for l in linhas
           if l["n_prompt"] != "0"][0]
    gerar = [float(l["avg_ts"]) for l in linhas
             if l["n_gen"] != "0"][0]
    return ler, gerar


def qualidade(arquivo):
    """Perplexidade, divergência KL e quanto a 1ª escolha
    coincide com a do BF16."""
    _, log = llama("perplexity", "-m", arquivo, "-t", "8",
                   "-c", "256", "--kl-divergence-base",
                   "base.kld", "--kl-divergence")
    achar = {"ppl": r"Mean PPL\(Q\)\s*:\s*([\d.]+)",
             "kl": r"Mean\s+KLD:\s*([\d.]+)",
             "mesma": r"Same top p:\s*([\d.]+)"}
    return {k: float(re.search(p, log).group(1))
            for k, p in achar.items()}


partes = [t for ano in (2026, 2026)
          for _, _, t in regulamento.regulamento(ano)]
partes += [t for _, t in estatuto.artigos() + guia.itens()]
with open("texto_clube.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(partes))
_, log = llama("perplexity", "-m", BASE, "-f",
               "texto_clube.txt", "-c", "256", "-t", "8",
               "--kl-divergence-base", "base.kld")
ppl_base = float(re.search(r"PPL = ([\d.]+)", log).group(1))

print("tipo   tamanho    ler  gerar  perplex.     KL"
      "  mesma 1ª")
for tipo in ["BF16"] + TIPOS:
    arquivo = BASE.replace("BF16", tipo)
    if not os.path.exists(arquivo):
        llama("quantize", BASE, arquivo, tipo)
    ler, gerar = velocidades(arquivo)
    if tipo == "BF16":                      # o BF16 é a régua
        q = {"ppl": ppl_base, "kl": 0.0, "mesma": 100.0}
    else:
        q = qualidade(arquivo)
    print(f"{tipo:6s} {os.path.getsize(arquivo) / 1e9:5.2f} GB"
          f" {ler:6.0f} {gerar:6.1f} {q['ppl']:9.2f}"
          f" {q['kl']:6.3f} {q['mesma']:8.1f}%")
