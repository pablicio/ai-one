# AI One — Volume 1 · Mathematics for AI

<p align="center">
  <a href="../../pt/v1/README.md"><img src="https://img.shields.io/badge/PT-Português-6b7280?style=for-the-badge" alt="Português"></a>
  &nbsp;
  <a href="README.md"><img src="https://img.shields.io/badge/EN-English-1D4ED8?style=for-the-badge" alt="English"></a>
</p>

<p align="center">
  <a href="../v1/"><img src="https://img.shields.io/badge/v1-Math-009739?style=for-the-badge" alt="Volume 1 · Mathematics for AI"></a>
  <a href="../v2/"><img src="https://img.shields.io/badge/v2-Data-6b7280?style=for-the-badge" alt="Volume 2 · Programming and Data"></a>
  <a href="../v3/"><img src="https://img.shields.io/badge/v3-ML-6b7280?style=for-the-badge" alt="Volume 3 · Machine Learning"></a>
  <a href="../v4/"><img src="https://img.shields.io/badge/v4-Nets-6b7280?style=for-the-badge" alt="Volume 4 · Neural Networks"></a>
</p>
<p align="center">
  <a href="../v5/"><img src="https://img.shields.io/badge/v5-Vision-6b7280?style=for-the-badge" alt="Volume 5 · Computer Vision"></a>
  <a href="../../pt/v6/"><img src="https://img.shields.io/badge/v6-Seq-6b7280?style=for-the-badge" alt="Volume 6 · Sequences and Memory"></a>
  <a href="../../pt/v7/"><img src="https://img.shields.io/badge/v7-GANs-6b7280?style=for-the-badge" alt="Volume 7 · Autoencoders and GANs"></a>
  <a href="../../pt/v8/"><img src="https://img.shields.io/badge/v8-Transformers-6b7280?style=for-the-badge" alt="Volume 8 · Attention and Transformers"></a>
</p>

<p align="center">
  <a href="https://www.pensarbem.com.br/ai-one-v1"><img src="../../docs/covers/ai-one-v1-en.png" alt="Cover Volume 1 · Mathematics for AI" width="220"></a>
</p>

<p align="center">
  <a href="https://www.pensarbem.com.br/ai-one-v1"><img src="https://img.shields.io/badge/Preview-volume_1-009739?style=for-the-badge" alt="Preview of volume 1"></a>
  &nbsp;
  <a href="https://www.amazon.com.br/dp/B0HHX87HW4"><img src="https://img.shields.io/badge/Amazon-buy-FF9900?style=for-the-badge" alt="Buy on Amazon"></a>
</p>

A vinyl shop in Recife. The AI pitch has 41 slides and slide 27 has a formula. You learn functions, vectors, matrices, gradient and probability to read that slide — then you build your own recommender.

```mermaid
flowchart LR
  D[Catálogo de discos] --> V[Vetores de gosto]
  V --> S[Similaridade / cosseno]
  S --> G[Descida do gradiente]
  G --> R[Recomendador de bolso]
```


Chapter folders under `chapters/` match the English edition filenames.

## Run this

The book is at pensarbem.com.br. This folder is the lab: code from each page, in chapter order. In this folder, build the image and start a shell.

```bash
cd .
docker build -t book .
docker run --rm -it -v "${PWD}:/projeto" book bash
```

In PowerShell the volume is `"${PWD}:/projeto"`. If `projeto-final/` (or `projeto/`) is there, that is the system at the last chapter.
