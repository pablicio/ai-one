# AI One — companion source code

<p align="center">
  <a href="../README.md"><img src="https://img.shields.io/badge/PT-Português-6b7280?style=for-the-badge" alt="Português"></a>
  &nbsp;
  <a href="README.md"><img src="https://img.shields.io/badge/EN-English-1D4ED8?style=for-the-badge" alt="English"></a>
</p>


<p align="center">
  <a href="https://www.pensarbem.com.br/ai-one-v1"><img src="../docs/covers/ai-one-v1-en.png" alt="Cover AI One Volume 1 · Mathematics for AI" width="180"></a>
  <a href="https://www.pensarbem.com.br/ai-one-v2"><img src="../docs/covers/ai-one-v2-en.png" alt="Cover AI One Volume 2 · Programming and Data" width="180"></a>
  <a href="https://www.pensarbem.com.br/ai-one-v3"><img src="../docs/covers/ai-one-v3-en.png" alt="Cover AI One Volume 3 · Machine Learning" width="180"></a>
  <a href="https://www.pensarbem.com.br/ai-one-v4"><img src="../docs/covers/ai-one-v4-en.png" alt="Cover AI One Volume 4 · Neural Networks" width="180"></a>
  <a href="https://www.pensarbem.com.br/ai-one-v5"><img src="../docs/covers/ai-one-v5-en.png" alt="Cover AI One Volume 5 · Computer Vision" width="180"></a>
  <a href="https://www.pensarbem.com.br/ai-one-v6"><img src="../docs/covers/ai-one-v6-en.png" alt="Cover AI One Volume 6 · Sequences and Memory" width="180"></a>
  <a href="https://www.pensarbem.com.br/ai-one-v7"><img src="../docs/covers/ai-one-v7-en.png" alt="Cover AI One Volume 7 · Autoencoders and GANs" width="180"></a>
  <a href="https://www.pensarbem.com.br/ai-one-v8"><img src="../docs/covers/ai-one-v8-en.png" alt="Cover AI One Volume 8 · Attention and Transformers" width="180"></a>
</p>

**From the math to an agent in production — twelve volumes, one ladder.**

Official examples, Docker images and final projects for the **AI One** series from [Editora Pensar Bem](https://www.pensarbem.com.br/tecnologia). The e-book is not in this repository. What you get here is the code the book builds, chapter by chapter, so you can run it, break it and fix it.

<p align="center">
  [![Preview and buy](https://img.shields.io/badge/Pensar_Bem-preview-009739?style=for-the-badge)](https://www.pensarbem.com.br/ai-one-v1)
  [![Amazon](https://img.shields.io/badge/Amazon-buy-FF9900?style=for-the-badge)](https://www.amazon.com.br/dp/B0HHX87HW4)
  [![Portuguese edition](https://img.shields.io/badge/Edição-português-009739?style=for-the-badge)](https://www.pensarbem.com.br/ai-one-v1)
</p>
<p align="center">
  [![Preview and buy](https://img.shields.io/badge/Pensar_Bem-preview-009739?style=for-the-badge)](https://www.pensarbem.com.br/ai-one-v2)
  [![Amazon](https://img.shields.io/badge/Amazon-buy-FF9900?style=for-the-badge)](https://www.amazon.com.br/dp/B0H85JRK3T)
  [![Portuguese edition](https://img.shields.io/badge/Edição-português-009739?style=for-the-badge)](https://www.pensarbem.com.br/ai-one-v2)
</p>

## Why this repository exists

Every Pensar Bem programming book teaches by building a real system. This repository is the lab bench: one folder per chapter, the file as it stood at that point in the story, a Dockerfile with pinned versions, and a final project when the volume ships a full system.

Search terms this archive is built to answer: source code artificial intelligence Python PyTorch machine learning deep learning transformers LLM.

## Volumes in this repository

| Book | Folder | Page |
|---|---|---|
| AI One · Volume 1 · Mathematics for AI | [en/v1/](v1/) | [https://www.pensarbem.com.br/ai-one-v1](https://www.pensarbem.com.br/ai-one-v1) |
| AI One · Volume 2 · Programming and Data | [en/v2/](v2/) | [https://www.pensarbem.com.br/ai-one-v2](https://www.pensarbem.com.br/ai-one-v2) |
| AI One · Volume 3 · Machine Learning | [en/v3/](v3/) | [https://www.pensarbem.com.br/ai-one-v3](https://www.pensarbem.com.br/ai-one-v3) |
| AI One · Volume 4 · Neural Networks | [en/v4/](v4/) | [https://www.pensarbem.com.br/ai-one-v4](https://www.pensarbem.com.br/ai-one-v4) |
| AI One · Volume 5 · Computer Vision | [en/v5/](v5/) | [https://www.pensarbem.com.br/ai-one-v5](https://www.pensarbem.com.br/ai-one-v5) |
| AI One · Volume 6 · Sequences and Memory | [../pt/v6/](../pt/v6/) | [https://www.pensarbem.com.br/ai-one-v6](https://www.pensarbem.com.br/ai-one-v6) |
| AI One · Volume 7 · Autoencoders and GANs | [../pt/v7/](../pt/v7/) | [https://www.pensarbem.com.br/ai-one-v7](https://www.pensarbem.com.br/ai-one-v7) |
| AI One · Volume 8 · Attention and Transformers | [../pt/v8/](../pt/v8/) | [https://www.pensarbem.com.br/ai-one-v8](https://www.pensarbem.com.br/ai-one-v8) |

## How to run it

1. Clone this repository.
2. Open the volume folder. English trees live under `en/v1` when the English edition has its own filenames; otherwise use `pt/v1` (chapter slugs match the Portuguese edition, which the English book also uses).
3. Follow that folder's README for the Docker command.

```bash
git clone <this-repo-url> ai-one
cd ai-one/pt/v1
```

In PowerShell the Docker volume is `"${PWD}:/projeto"`.

## The book, not the zip

PDF and EPUB — story, commented failures and a free preview — live at [pensarbem.com.br/tecnologia](https://www.pensarbem.com.br/tecnologia). If a file appears in more than one chapter, each chapter folder keeps the version from that point in the book.

### AI One — Volume 1 · Mathematics for AI

The mathematics that artificial intelligence actually uses, from scratch, inside a New Orleans vinyl shop that was handed a forty-one-slide AI proposal for $186,000. Functions, logarithms, vectors, matrices, eigenvectors, derivatives, gradient, probability, Bayes, distributions and entropy — each one learned in order to check a vendor's promise, calculated by hand, checked in Python and drawn as a graph. At the end, the shop's partner reads slide 27 and builds the recommender herself.

Code: `en/v1/`. Book: [https://www.pensarbem.com.br/ai-one-v1](https://www.pensarbem.com.br/ai-one-v1).
### AI One — Volume 2 · Programming and Data

Python from scratch to a data pipeline an auditor can run again, inside a New Mexico solar co-op that sent $47,000 of credit to the wrong people. Types, collections, functions, errors, files, classes and packages; NumPy for fourteen million inverter readings; pandas to clean member IDs with and without dashes, Wh that became kWh and a day that starts at 9 p.m.; honest charts, reproducibility, Git, tests and complexity — all of it for the membership meeting on Saturday, April 24.

Code: `en/v2/`. Book: [https://www.pensarbem.com.br/ai-one-v2](https://www.pensarbem.com.br/ai-one-v2).
### AI One — Volume 3 · Machine Learning

Classical machine learning from scratch, inside a New Orleans microlending fintech that has to bring the default rate from 7.9% to 6.5% by June 30 or lose the $15 million line that funds the loans. Regression, logistic regression, KNN, Naive Bayes, SVM, trees, Random Forest, gradient boosting, k-means, PCA and anomaly detection, with validation that does not fool itself, a metric in dollars, leakage hunted down, an explanation for the customer who was refused and fairness measured by group.

Code: `en/v3/`. Book: [https://www.pensarbem.com.br/ai-one-v3](https://www.pensarbem.com.br/ai-one-v3).
### AI One — Volume 4 · Neural Networks

Neural networks from the first neuron, inside the admissions-exam scoring committee of a state university in Ohio that has to read seven hundred and thirty-eight thousand handwritten digits without repeating last year's disaster: 2.3% misread and thirty-seven lawsuits. Perceptron, XOR, activations, losses, computational graph, backpropagation by hand, an eighty-line derivative engine, an MLP in NumPy, optimizers, initialization, normalization, regularization and only then PyTorch — with calibration, rejection for human review and an audit trail that will stand up in court.

Code: `en/v4/`. Book: [https://www.pensarbem.com.br/ai-one-v4](https://www.pensarbem.com.br/ai-one-v4).
### AI One — Volume 5 · Computer Vision

Computer vision with convolutional networks, inside a Kona coffee agtech whose app tells the grower whether a leaf has rust, Cercospora or leaf miner — and that used to confuse disease with shade, a rotated leaf with another plant and a blue table with rust. Convolution by hand, LeNet, AlexNet, VGG and ResNet, data augmentation, transfer learning, Grad-CAM, box detection, U-Net segmentation and severity measured as a percentage of the leaf, up to the day of the field validation.

Code: `en/v5/`. Book: [https://www.pensarbem.com.br/ai-one-v5](https://www.pensarbem.com.br/ai-one-v5).
### AI One — Volume 6 · Sequences and Memory

Recurrent networks from scratch, inside the Office of Emergency Management of a town on the Chemung River that evacuated three thousand four hundred people for a false alarm and needs a warning system it can trust before the next storm season. Time series, windows, RNNs, backpropagation through time, the vanishing gradient, LSTM, GRU, multi-hour forecasts, uncertainty, extreme events, embeddings, message classification, bidirectional networks and encoder-decoders — measured against the staff gauge of a volunteer observer who has read the river since 1983.

Code: `pt/v6/` (Portuguese filenames, same programs). Book: [https://www.pensarbem.com.br/ai-one-v6](https://www.pensarbem.com.br/ai-one-v6).
### AI One — Volume 7 · Autoencoders and GANs

Generative learning from scratch, inside a knitting mill in Burlington, North Carolina, that needs to find defects nobody ever labeled and launch a collection of new prints created from a 1961 archive — with the designer who drew half of it looking over its shoulder. Autoencoders, latent space, denoising, anomaly detection, the VAE and the reparameterization trick, GANs, DCGAN, conditional GANs, mode collapse, evaluating generators and the test that uncovers the copied print.

Code: `pt/v7/` (Portuguese filenames, same programs). Book: [https://www.pensarbem.com.br/ai-one-v7](https://www.pensarbem.com.br/ai-one-v7).
### AI One — Volume 8 · Attention and Transformers

Attention and Transformers from scratch, inside an Albuquerque startup that reads city legal notices for construction companies and missed the $14 million bid its biggest client wanted, because the notice said "streetscape rehabilitation" and the search looked for "paving". Attention over the encoder-decoder, query, key and value, self-attention, multiple heads, position, the Transformer block, BPE tokenization, a small GPT trained from scratch, temperature and hallucination, scaling, BERT, fine-tuning, entity extraction, search by meaning and a first look at multimodal models.

Code: `pt/v8/` (Portuguese filenames, same programs). Book: [https://www.pensarbem.com.br/ai-one-v8](https://www.pensarbem.com.br/ai-one-v8).

## Upcoming volumes

Companion code lands here when the volume finishes review.

- [Volume 9 · Modern Generative Models](https://www.pensarbem.com.br/ai-one-v9)
- [Volume 10 · LLMs, from Model to Agent](https://www.pensarbem.com.br/ai-one-v10)
- [Volume 11 · AI in Production](https://www.pensarbem.com.br/ai-one-v11)
- [Volume 12 · Agentes Conectados](https://www.pensarbem.com.br/ai-one-v12)

## Languages

- **Português:** [../README.md](../README.md) and code under `pt/`.
- **English:** this page. English-named sources, when they exist, live under `en/`.

## License

Companion code is MIT (Thiago Nogueira / Editora Pensar Bem). Book text, covers and art belong to the publisher and are not in this repository.

— [Editora Pensar Bem](https://www.pensarbem.com.br) · [technology catalog](https://www.pensarbem.com.br/tecnologia)
