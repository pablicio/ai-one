# AI One — Volume 1 · Matemática para IA

<p align="center">
  <a href="README.md"><img src="https://img.shields.io/badge/PT-Português-009739?style=for-the-badge" alt="Português"></a>
  &nbsp;
  <a href="../../en/v1/README.md"><img src="https://img.shields.io/badge/EN-English-6b7280?style=for-the-badge" alt="English"></a>
</p>

<p align="center">
  <a href="../v1/"><img src="https://img.shields.io/badge/v1-Matematica-009739?style=for-the-badge" alt="Volume 1 · Matemática para IA"></a>
  <a href="../v2/"><img src="https://img.shields.io/badge/v2-Dados-6b7280?style=for-the-badge" alt="Volume 2 · Programação e Dados"></a>
  <a href="../v3/"><img src="https://img.shields.io/badge/v3-ML-6b7280?style=for-the-badge" alt="Volume 3 · Machine Learning"></a>
  <a href="../v4/"><img src="https://img.shields.io/badge/v4-Redes-6b7280?style=for-the-badge" alt="Volume 4 · Redes Neurais"></a>
</p>
<p align="center">
  <a href="../v5/"><img src="https://img.shields.io/badge/v5-Visao-6b7280?style=for-the-badge" alt="Volume 5 · Visão Computacional"></a>
  <a href="../v6/"><img src="https://img.shields.io/badge/v6-Sequencias-6b7280?style=for-the-badge" alt="Volume 6 · Sequências e Memória"></a>
  <a href="../v7/"><img src="https://img.shields.io/badge/v7-GANs-6b7280?style=for-the-badge" alt="Volume 7 · Autoencoders e GANs"></a>
  <a href="../v8/"><img src="https://img.shields.io/badge/v8-Transformers-6b7280?style=for-the-badge" alt="Volume 8 · Atenção e Transformers"></a>
</p>
<p align="center">
  <a href="../v9/"><img src="https://img.shields.io/badge/v9-Generativos-6b7280?style=for-the-badge" alt="Volume 9 · Modelos Generativos Modernos"></a>
  <a href="../v10/"><img src="https://img.shields.io/badge/v10-LLMs-6b7280?style=for-the-badge" alt="Volume 10 · LLMs, do Modelo ao Agente"></a>
  <a href="../v11/"><img src="https://img.shields.io/badge/v11-Producao-6b7280?style=for-the-badge" alt="Volume 11 · IA em Produção"></a>
  <a href="../v12/"><img src="https://img.shields.io/badge/v12-Agentes-6b7280?style=for-the-badge" alt="Volume 12 · Agentes Conectados"></a>
</p>

<p align="center">
  <a href="https://www.pensarbem.com.br/ai-one-v1"><img src="../../docs/covers/ai-one-v1.png" alt="Capa Volume 1 · Matemática para IA" width="220"></a>
</p>

<p align="center">
  <a href="https://www.pensarbem.com.br/ai-one-v1"><img src="https://img.shields.io/badge/Prévia-volume_1-009739?style=for-the-badge" alt="Prévia do volume 1"></a>
  &nbsp;
  <a href="https://www.amazon.com.br/dp/B0HHX87HW4"><img src="https://img.shields.io/badge/Amazon-comprar-FF9900?style=for-the-badge" alt="Comprar na Amazon"></a>
</p>

Loja de discos no Recife. A proposta de IA tem 41 slides e um slide 27 com uma fórmula. Você aprende função, vetor, matriz, gradiente e probabilidade para ler aquele slide — e no fim constrói o próprio recomendador.

```mermaid
flowchart LR
  D[Catálogo de discos] --> V[Vetores de gosto]
  V --> S[Similaridade / cosseno]
  S --> G[Descida do gradiente]
  G --> R[Recomendador de bolso]
```


Cada pasta em `capitulos/` é o programa daquele capítulo, conferido contra a saída da página. Quando o volume tem gerador de dados ou projeto, ele está em `projeto/`.

## Rodar

O livro está em pensarbem.com.br. Aqui é o laboratório: o código da página, na ordem dos capítulos. Nesta pasta, monte a imagem e abra um terminal.

```bash
cd .
docker build -t livro .
docker run --rm -it -v "${PWD}:/projeto" livro bash
```

No PowerShell o volume fica `"${PWD}:/projeto"`. Quando tem `projeto-final/` (ou `projeto/`), é o sistema no último capítulo.


## Com quem este livro conversa

- **[Série AI One](../../README.md)** — a escada completa, volume a volume
- **[Python One](../../../python-one/)** — a linguagem que os volumes 2 em diante assumem
