"""Quanta memória o treino pede, sem contar as ativações: a
conta por parâmetro do ajuste completo, do LoRA e do QLoRA."""
TAMANHOS = {"0,6B": 0.6e9, "4B": 4e9, "9B": 9e9}
ADAPTADOR = 0.01         # 1% dos pesos no adaptador, com folga
GB = 1e9


def completo(n):
    # pesos e gradientes em bf16 (2 + 2), cópia em fp32 (4),
    # os dois momentos do AdamW em fp32 (4 + 4)
    return n * (2 + 2 + 4 + 4 + 4)


def lora(n):
    # a base congelada em bf16; o adaptador paga os 16 bytes
    return n * 2 + n * ADAPTADOR * 16


def qlora(n):
    # a base em 4 bits (0,5 byte) mais as constantes da
    # quantização (0,127 bit por peso, com a dupla quantização)
    return n * (0.5 + 0.127 / 8) + n * ADAPTADOR * 16


print("GB, sem as ativações")
print("modelo  completo     LoRA    QLoRA")
for nome, n in TAMANHOS.items():
    print(f"{nome:6s} {completo(n) / GB:9.1f} "
          f"{lora(n) / GB:8.1f} {qlora(n) / GB:8.1f}")
