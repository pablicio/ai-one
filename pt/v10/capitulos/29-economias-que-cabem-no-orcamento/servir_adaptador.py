import time
from pathlib import Path

import torch
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer

from assistente.modelos import pasta
from assistente.rotulos import classifica

NOME = "Qwen/Qwen3-0.6B"
MSGS = ["égua, que horas abre o portão?",
        "debitaram duas vezes, sócio 120334",
        "o juiz roubou a gente hoje"]


def mb(caminho):
    arquivos = Path(caminho).rglob("*")
    return sum(a.stat().st_size for a in arquivos
               if a.is_file()) / 1e6


base_pasta = pasta(NOME)
print(f"modelo base:        {mb(base_pasta):7.1f} MB")
print(f"adaptador de rotas: {mb('adaptador_rotas'):7.1f} MB")
print(f"adaptador de tom:   {mb('adaptador_tom'):7.1f} MB")

tok = AutoTokenizer.from_pretrained(NOME)
base = AutoModelForCausalLM.from_pretrained(
    NOME, dtype=torch.float32)
# uma base na memória, dois adaptadores com nome
modelo = PeftModel.from_pretrained(base, "adaptador_rotas",
                                   adapter_name="rotas")
modelo.load_adapter("adaptador_tom", adapter_name="tom")
modelo.eval()

print("\nmensagem -> sem adaptador | rotas")
for texto in MSGS:
    with modelo.disable_adapter():
        sem = classifica(modelo, tok, texto)
    modelo.set_adapter("rotas")
    com = classifica(modelo, tok, texto)
    print(f"  {texto[:34]:34s} {sem:7s} | {com}")

# juntar: soma B·A aos pesos da base e joga o adaptador fora
inicio = time.time()
modelo.set_adapter("rotas")
separado = [classifica(modelo, tok, t) for t in MSGS]
t_separado = time.time() - inicio
junto = modelo.merge_and_unload(adapter_names=["rotas"])
inicio = time.time()
juntas = [classifica(junto, tok, t) for t in MSGS]
t_junto = time.time() - inicio
print(f"\nseparado: {separado}, {t_separado:.1f} s")
print(f"junto:    {juntas}, {t_junto:.1f} s")
