# AI One — Volume 3 · Machine Learning

<p align="center">
  <a href="../../README.md"><img src="https://img.shields.io/badge/PT-Português-6b7280?style=for-the-badge" alt="Português"></a>
  &nbsp;
  <a href="../README.md"><img src="https://img.shields.io/badge/EN-English-1D4ED8?style=for-the-badge" alt="English"></a>
</p>

<p align="center">
  <a href="https://www.pensarbem.com.br/ai-one-v3"><img src="../../docs/covers/ai-one-v3-en.png" alt="Cover Volume 3 · Machine Learning" width="220"></a>
</p>

<p align="center">
  [![Preview](https://img.shields.io/badge/Pensar_Bem-preview-009739?style=for-the-badge)](https://www.pensarbem.com.br/ai-one-v3)
  [![Amazon](https://img.shields.io/badge/Amazon-buy-FF9900?style=for-the-badge)](https://www.amazon.com.br/dp/B0HG5QHF5T)
</p>

A microcredit fintech in Salvador. The model must refuse and explain in reais, not in training AUC. scikit-learn, leakage, fairness, the model file and the world that changes after deploy.

```mermaid
flowchart LR
  DADOS[Carteira] --> SPLIT[Treino / teste]
  SPLIT --> M[Modelo]
  M --> MET[Métrica em reais]
  M --> ARQ[Arquivo do modelo]
```


Chapter folders under `chapters/` match the English edition filenames.

## How to follow the book

The e-book teaches; this folder lets the program run. Open `.`, build the image and start a shell. Each chapter has an examples folder — the file **as it stood at that point in the story**, not the finished system.

```bash
cd .
docker build -t book .
docker run --rm -it -v "${PWD}:/projeto" book bash
```

In PowerShell the volume is `"${PWD}:/projeto"`. The final project, when present, is the whole system at the last chapter — useful once you have built the pieces.
