import matplotlib.pyplot as plt

MARCOS = [(1966, "ELIZA"), (1972, "PARRY"),
          (1976, "MYCIN, o sistema especialista"),
          (1980, "R1/XCON, na indústria"),
          (1995, "A.L.I.C.E."),
          (2011, "Siri; Watson no Jeopardy!"), (2014, "Alexa"),
          (2017, "o Transformer"), (2020, "GPT-3"),
          (2022, "ChatGPT"), (2023, "Llama: pesos abertos"),
          (2024, "modelos que raciocinam"),
          (2026, "Qwen3.5: 4 bilhões de pesos num notebook")]

fig, ax = plt.subplots(figsize=(7, 4.6))
for i, (ano, nome) in enumerate(MARCOS):
    y = len(MARCOS) - i
    ax.plot(ano, y, "o", color="C3" if ano < 2017 else "C0")
    ax.text(ano + 0.8, y, f"{ano}  {nome}", va="center",
            fontsize=8)
ax.axvline(2017, color="0.6", linestyle="--", linewidth=1)
ax.set_xlim(1962, 2050)
ax.set_yticks([])
ax.set_xlabel("ano")
for lado in ("left", "right", "top"):
    ax.spines[lado].set_visible(False)
fig.tight_layout()
fig.savefig("linha_do_tempo.png", dpi=300)
