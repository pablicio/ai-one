import csv
import io
import subprocess

MODELO = "/cache/modelos/Qwen3.5-4B-Q4_K_M.gguf"
saida = subprocess.run(
    ["llama", "bench", "-m", MODELO, "-t", "4,8,11",
     "-p", "512", "-n", "64", "-r", "2", "-o", "csv"],
    capture_output=True, text=True).stdout
print("núcleos   ler (tok/s)   gerar (tok/s)")
linhas = list(csv.DictReader(io.StringIO(saida)))
for t in ("4", "8", "11"):
    ler = [float(l["avg_ts"]) for l in linhas
           if l["n_threads"] == t and l["n_prompt"] != "0"][0]
    gerar = [float(l["avg_ts"]) for l in linhas
             if l["n_threads"] == t and l["n_gen"] != "0"][0]
    print(f"{t:>7s} {ler:13.1f} {gerar:15.1f}")
