# AI One

<p align="center">
  <a href="README.md"><img src="https://img.shields.io/badge/PT-Português-009739?style=for-the-badge" alt="Português"></a>
  &nbsp;
  <a href="en/README.md"><img src="https://img.shields.io/badge/EN-English-6b7280?style=for-the-badge" alt="English"></a>
</p>

<p align="center">
  <a href="https://www.pensarbem.com.br/ai-one-v1"><img src="docs/covers/ai-one-v1.png" alt="Capa Volume 1 · Matemática para IA" width="110"></a>
  <a href="https://www.pensarbem.com.br/ai-one-v2"><img src="docs/covers/ai-one-v2.png" alt="Capa Volume 2 · Programação e Dados" width="110"></a>
  <a href="https://www.pensarbem.com.br/ai-one-v3"><img src="docs/covers/ai-one-v3.png" alt="Capa Volume 3 · Machine Learning" width="110"></a>
  <a href="https://www.pensarbem.com.br/ai-one-v4"><img src="docs/covers/ai-one-v4.png" alt="Capa Volume 4 · Redes Neurais" width="110"></a>
  <a href="https://www.pensarbem.com.br/ai-one-v5"><img src="docs/covers/ai-one-v5.png" alt="Capa Volume 5 · Visão Computacional" width="110"></a>
  <a href="https://www.pensarbem.com.br/ai-one-v6"><img src="docs/covers/ai-one-v6.png" alt="Capa Volume 6 · Sequências e Memória" width="110"></a>
  <a href="https://www.pensarbem.com.br/ai-one-v7"><img src="docs/covers/ai-one-v7.png" alt="Capa Volume 7 · Autoencoders e GANs" width="110"></a>
  <a href="https://www.pensarbem.com.br/ai-one-v8"><img src="docs/covers/ai-one-v8.png" alt="Capa Volume 8 · Atenção e Transformers" width="110"></a>
</p>


Doze volumes, uma escada. Cada um é um livro inteiro, com empresa, prazo e um slide 27 da Synapsys para o leitor aprender a ler. Este repositório tem o código conferido dos volumes 1 a 8. Os volumes 9 a 12 (generativos, LLMs, produção, agentes) entram quando a conferência fecha.

<p align="center">
  [![Prévia e compra](https://img.shields.io/badge/Pensar_Bem-prévia_e_compra-009739?style=for-the-badge)](https://www.pensarbem.com.br/ai-one-v1)
  [![Amazon](https://img.shields.io/badge/Amazon-comprar-FF9900?style=for-the-badge)](https://www.amazon.com.br/dp/B0HHX87HW4)
</p>
<p align="center">
  [![Prévia e compra](https://img.shields.io/badge/Pensar_Bem-prévia_e_compra-009739?style=for-the-badge)](https://www.pensarbem.com.br/ai-one-v2)
  [![Amazon](https://img.shields.io/badge/Amazon-comprar-FF9900?style=for-the-badge)](https://www.amazon.com.br/dp/B0H85JRK3T)
</p>
<p align="center">
  [![Prévia e compra](https://img.shields.io/badge/Pensar_Bem-prévia_e_compra-009739?style=for-the-badge)](https://www.pensarbem.com.br/ai-one-v8)
  [![Amazon](https://img.shields.io/badge/Amazon-comprar-FF9900?style=for-the-badge)](https://www.amazon.com.br/dp/B0HRT8KFTL)
</p>

## A escada

```mermaid
flowchart LR
  V1[v1 Matemática] --> V2[v2 Dados]
  V2 --> V3[v3 Machine Learning]
  V3 --> V4[v4 Redes neurais]
  V4 --> V5[v5 Visão]
  V4 --> V6[v6 Sequências]
  V5 --> V7[v7 Autoencoders e GANs]
  V6 --> V8[v8 Transformers]
  V8 --> V9[v9 Generativos]
  V9 --> V10[v10 LLMs]
  V10 --> V11[v11 Produção]
  V11 --> V12[v12 Agentes]
```


Não é uma coleção de tutoriais. O volume 1 dá a matemática; o 2, o Python e o dado; o 3, o modelo clássico; o 4, a rede; 5 e 6 especializam visão e sequência; 7 gera; 8 atende. Cada um herda o anterior e nunca aponta para a frente.

- [`pt/v1/`](pt/v1/) — **Volume 1 · Matemática para IA.** Loja de discos no Recife. A proposta de IA tem 41 slides e um slide 27 com uma fórmula. Você aprende função, vetor, matriz, gradiente e probabilidade para ler aquele slide — e no fim constrói o próprio recomendador. Livro: [https://www.pensarbem.com.br/ai-one-v1](https://www.pensarbem.com.br/ai-one-v1).
- [`pt/v2/`](pt/v2/) — **Volume 2 · Programação e Dados.** Cooperativa solar em Pirenópolis. R$ 47 mil de crédito foram para as pessoas erradas. Python, NumPy, pandas, Git e testes até o pipeline do rateio rodar sozinho, duas vezes, com o mesmo número. Livro: [https://www.pensarbem.com.br/ai-one-v2](https://www.pensarbem.com.br/ai-one-v2).
- [`pt/v3/`](pt/v3/) — **Volume 3 · Machine Learning.** Fintech de microcrédito em Salvador. O modelo tem de recusar e explicar em reais, não em AUC de treino. scikit-learn, vazamento, justiça, o arquivo do modelo e o mundo que muda depois do deploy. Livro: [https://www.pensarbem.com.br/ai-one-v3](https://www.pensarbem.com.br/ai-one-v3).
- [`pt/v4/`](pt/v4/) — **Volume 4 · Redes Neurais.** Vestibular em Guarapuava. Rede que lê a resposta manuscrita: perceptron, MLP, backprop, PyTorch, o laço de treino — e a auditoria de quem foi prejudicado pelo OCR '99,9%'. Livro: [https://www.pensarbem.com.br/ai-one-v4](https://www.pensarbem.com.br/ai-one-v4).
- [`pt/v5/`](pt/v5/) — **Volume 5 · Visão Computacional.** Folha de café em Venda Nova do Imigrante. Convolução, CNN, detecção, segmentação, Grad-CAM. O diagnóstico tem de apontar a folha, não só a classe. Livro: [https://www.pensarbem.com.br/ai-one-v5](https://www.pensarbem.com.br/ai-one-v5).
- [`pt/v6/`](pt/v6/) — **Volume 6 · Sequências e Memória.** Vale do Itajaí. O nível do rio e o SMS da Defesa Civil. RNN, LSTM, GRU, o gradiente que some, embeddings. Previsão que chega a tempo de evacuar. Livro: [https://www.pensarbem.com.br/ai-one-v6](https://www.pensarbem.com.br/ai-one-v6).
- [`pt/v7/`](pt/v7/) — **Volume 7 · Autoencoders e GANs.** Malha de 1961 em Nova Friburgo. Autoencoder, VAE, GAN. Defeito sem rótulo e estampa nova sem copiar o catálogo da concorrente. Livro: [https://www.pensarbem.com.br/ai-one-v7](https://www.pensarbem.com.br/ai-one-v7).
- [`pt/v8/`](pt/v8/) — **Volume 8 · Atenção e Transformers.** Diários oficiais em Brasília. Atenção, Transformer, um GPT pequeno treinado do zero, BERT, espaço de estados. Busca que acha o artigo, não a palavra. Livro: [https://www.pensarbem.com.br/ai-one-v8](https://www.pensarbem.com.br/ai-one-v8).

A edição em inglês dos volumes 1 a 5 tem nomes de arquivo próprios em [`en/v1`](en/v1/) … [`en/v5`](en/v5/).

## Como acompanhar o livro

O e-book ensina; esta pasta deixa o programa rodando. Entre em `pt/v1`, construa a imagem e abra um terminal nela. Cada capítulo do livro tem uma pasta de exemplos — a versão do arquivo **naquele ponto da história**, não a versão final.

```bash
cd pt/v1
docker build -t livro .
docker run --rm -it -v "${PWD}:/projeto" livro bash
```

No PowerShell o volume é `"${PWD}:/projeto"`. O projeto final, quando existe, é o sistema inteiro no estado do último capítulo — útil para ver o desenho completo depois de ter construído as peças.


## Com quem este livro conversa

- **[Python One](../python-one/)** — a linguagem e a API; o volume 2 da AI One assume Python de verdade
- **[SQL One](../sql-one/)** — o volume 10 guarda trechos e vetores em PostgreSQL
- **[Docker One](../docker-one/)** — cada volume roda numa imagem com versões fixadas
- **[Linux One](../linux-one/)** — o terminal do contêiner, pip, e o Jupyter no mesmo lugar

## Licença

O código é MIT (Thiago Nogueira / Editora Pensar Bem). O texto, as capas e as artes dos livros são da editora.

— [Editora Pensar Bem](https://www.pensarbem.com.br) · [catálogo de tecnologia](https://www.pensarbem.com.br/tecnologia)
