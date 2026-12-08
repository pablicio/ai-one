# AI One — Volume 5 · Computer Vision

<p align="center">
  <a href="../../README.md"><img src="https://img.shields.io/badge/PT-Português-6b7280?style=for-the-badge" alt="Português"></a>
  &nbsp;
  <a href="../README.md"><img src="https://img.shields.io/badge/EN-English-1D4ED8?style=for-the-badge" alt="English"></a>
</p>

<p align="center">
  <a href="https://www.pensarbem.com.br/ai-one-v5"><img src="../../docs/covers/ai-one-v5-en.png" alt="Cover Volume 5 · Computer Vision" width="220"></a>
</p>

<p align="center">
  [![Preview](https://img.shields.io/badge/Pensar_Bem-preview-009739?style=for-the-badge)](https://www.pensarbem.com.br/ai-one-v5)
  [![Amazon](https://img.shields.io/badge/Amazon-buy-FF9900?style=for-the-badge)](https://www.amazon.com.br/dp/B0HJY2BFYZ)
</p>

A coffee leaf in Venda Nova do Imigrante. Convolution, CNN, detection, segmentation, Grad-CAM. The diagnosis has to point at the leaf, not only name the class.

```mermaid
flowchart LR
  FOLHA[Foto da folha] --> CNN[CNN]
  CNN --> DET[Detecção]
  DET --> CAM[Grad-CAM]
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
