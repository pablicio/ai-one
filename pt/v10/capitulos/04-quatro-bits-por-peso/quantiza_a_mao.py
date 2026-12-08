import glob

import matplotlib.pyplot as plt
import numpy as np
from safetensors import safe_open

from assistente.modelos import pasta

NOME = "model.language_model.layers.3.mlp.down_proj.weight"
arquivo = glob.glob(pasta("Qwen/Qwen3.5-0.8B")
                    + "/*.safetensors")[0]
with safe_open(arquivo, "pt") as f:
    w = f.get_tensor(NOME).float().numpy()
blocos = w.reshape(-1, 32)                 # 32 pesos por bloco
print(NOME)
print(f"{w.shape}: {w.size:,} pesos em {len(blocos):,} blocos")


def q8_0(b):
    escala = np.abs(b).max(axis=1, keepdims=True) / 127
    q = np.round(b / escala)          # inteiros de -127 a 127
    return q * escala


def q4_0(b):
    i = np.abs(b).argmax(axis=1)       # o maior em módulo
    escala = b[np.arange(len(b)), i][:, None] / -8
    q = np.clip(np.round(b / escala), -8, 7)    # 16 níveis
    return q * escala


for nome, f, bits in [("Q8_0", q8_0, 8.5),
                      ("Q4_0", q4_0, 4.5)]:
    erro = blocos - f(blocos)
    rel = np.sqrt((erro**2).mean() / (blocos**2).mean())
    print(f"{nome}: {bits} bits por peso, erro relativo "
          f"{rel:.2%}, {w.size * bits / 8 / 2**20:.1f} MiB")
print(f"BF16: 16 bits por peso, {w.size * 2 / 2**20:.1f} MiB")

b = blocos[1000:1001]
print("bloco 1000, os 6 primeiros:")
print("  original:", np.round(b[0, :6], 4))
print("  4 bits:  ", np.round(q4_0(b)[0, :6], 4))

escala = b[0, np.abs(b).argmax()] / -8
fig, ax = plt.subplots(figsize=(6, 3))
for nivel in range(-8, 8):
    ax.axhline(nivel * escala, color="0.85", linewidth=0.8)
ax.plot(b[0], "o", color="C0", label="peso original (BF16)")
ax.plot(q4_0(b)[0], "x", color="C3", label="em 4 bits")
ax.set_xlabel("posição no bloco de 32")
ax.legend(fontsize=8)
fig.tight_layout()
fig.savefig("bloco.png", dpi=300)
