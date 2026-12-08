# AI One — código-fonte dos livros

<p align="center">
  <a href="README.md"><img src="https://img.shields.io/badge/PT-Português-009739?style=for-the-badge" alt="Português"></a>
  &nbsp;
  <a href="en/README.md"><img src="https://img.shields.io/badge/EN-English-6b7280?style=for-the-badge" alt="English"></a>
</p>


<p align="center">
  <a href="https://www.pensarbem.com.br/ai-one-v1"><img src="docs/covers/ai-one-v1.png" alt="Capa AI One Volume 1 · Matemática para IA" width="180"></a>
  <a href="https://www.pensarbem.com.br/ai-one-v2"><img src="docs/covers/ai-one-v2.png" alt="Capa AI One Volume 2 · Programação e Dados" width="180"></a>
  <a href="https://www.pensarbem.com.br/ai-one-v3"><img src="docs/covers/ai-one-v3.png" alt="Capa AI One Volume 3 · Machine Learning" width="180"></a>
  <a href="https://www.pensarbem.com.br/ai-one-v4"><img src="docs/covers/ai-one-v4.png" alt="Capa AI One Volume 4 · Redes Neurais" width="180"></a>
  <a href="https://www.pensarbem.com.br/ai-one-v5"><img src="docs/covers/ai-one-v5.png" alt="Capa AI One Volume 5 · Visão Computacional" width="180"></a>
  <a href="https://www.pensarbem.com.br/ai-one-v6"><img src="docs/covers/ai-one-v6.png" alt="Capa AI One Volume 6 · Sequências e Memória" width="180"></a>
  <a href="https://www.pensarbem.com.br/ai-one-v7"><img src="docs/covers/ai-one-v7.png" alt="Capa AI One Volume 7 · Autoencoders e GANs" width="180"></a>
  <a href="https://www.pensarbem.com.br/ai-one-v8"><img src="docs/covers/ai-one-v8.png" alt="Capa AI One Volume 8 · Atenção e Transformers" width="180"></a>
</p>

**Da matemática ao agente em produção — doze volumes, uma escada.**

Acervo oficial de exemplos, Docker e projetos finais da série **AI One**, da [Editora Pensar Bem](https://www.pensarbem.com.br/tecnologia). O e-book não entra neste repositório: aqui está o código que o livro constrói, capítulo a capítulo, para você rodar, quebrar e consertar.

<p align="center">
  [![Prévia e compra](https://img.shields.io/badge/Pensar_Bem-prévia_e_compra-009739?style=for-the-badge)](https://www.pensarbem.com.br/ai-one-v1)
  [![Amazon](https://img.shields.io/badge/Amazon-comprar-FF9900?style=for-the-badge)](https://www.amazon.com.br/dp/B0HHX87HW4)
</p>

<p align="center">
  [![Prévia e compra](https://img.shields.io/badge/Pensar_Bem-prévia_e_compra-009739?style=for-the-badge)](https://www.pensarbem.com.br/ai-one-v2)
  [![Amazon](https://img.shields.io/badge/Amazon-comprar-FF9900?style=for-the-badge)](https://www.amazon.com.br/dp/B0H85JRK3T)
</p>

## Por que este repositório existe

Cada livro da Pensar Bem ensina construindo um sistema de verdade. Este repositório é o laboratório: pastas por capítulo, a versão do arquivo naquele ponto da história, o Dockerfile com as versões fixadas e, quando o volume fecha um sistema, o projeto final.

Palavras que o leitor busca e que este acervo cobre: código-fonte inteligência artificial Python PyTorch machine learning deep learning transformers LLM.

## Volumes neste repositório

| Livro | Pasta | Página |
|---|---|---|
| [AI One · Volume 1 · Matemática para IA](pt/v1/) | [`pt/v1/`](pt/v1/) | [https://www.pensarbem.com.br/ai-one-v1](https://www.pensarbem.com.br/ai-one-v1) |
| [AI One · Volume 2 · Programação e Dados](pt/v2/) | [`pt/v2/`](pt/v2/) | [https://www.pensarbem.com.br/ai-one-v2](https://www.pensarbem.com.br/ai-one-v2) |
| [AI One · Volume 3 · Machine Learning](pt/v3/) | [`pt/v3/`](pt/v3/) | [https://www.pensarbem.com.br/ai-one-v3](https://www.pensarbem.com.br/ai-one-v3) |
| [AI One · Volume 4 · Redes Neurais](pt/v4/) | [`pt/v4/`](pt/v4/) | [https://www.pensarbem.com.br/ai-one-v4](https://www.pensarbem.com.br/ai-one-v4) |
| [AI One · Volume 5 · Visão Computacional](pt/v5/) | [`pt/v5/`](pt/v5/) | [https://www.pensarbem.com.br/ai-one-v5](https://www.pensarbem.com.br/ai-one-v5) |
| [AI One · Volume 6 · Sequências e Memória](pt/v6/) | [`pt/v6/`](pt/v6/) | [https://www.pensarbem.com.br/ai-one-v6](https://www.pensarbem.com.br/ai-one-v6) |
| [AI One · Volume 7 · Autoencoders e GANs](pt/v7/) | [`pt/v7/`](pt/v7/) | [https://www.pensarbem.com.br/ai-one-v7](https://www.pensarbem.com.br/ai-one-v7) |
| [AI One · Volume 8 · Atenção e Transformers](pt/v8/) | [`pt/v8/`](pt/v8/) | [https://www.pensarbem.com.br/ai-one-v8](https://www.pensarbem.com.br/ai-one-v8) |

## Como usar

1. Clone este repositório (ou baixe só o volume que está lendo).
2. Entre na pasta do volume, em português: `pt/v1`, `pt/v2`, …
3. Siga o `README.md` da pasta — o comando Docker está lá.
4. Abra a pasta `capitulos/` do capítulo que está lendo e rode o arquivo.

```bash
git clone <url-deste-repositorio> ai-one
cd ai-one/pt/v1
```

No PowerShell o volume do Docker é `"${PWD}:/projeto"`.

## O livro, não o zip

O PDF e o EPUB — com a história, os erros comentados e a prévia grátis — ficam em [pensarbem.com.br/tecnologia](https://www.pensarbem.com.br/tecnologia). Este código é o acompanhamento. Se um arquivo aparece em mais de um capítulo, a pasta de cada capítulo guarda a versão daquele ponto do livro.

### AI One — Volume 1 · Matemática para IA

A matemática que a inteligência artificial usa, do zero, dentro de uma loja de discos de vinil do Recife que recebeu uma proposta de IA de quarenta e um slides e R$ 186 mil. Funções, logaritmos, vetores, matrizes, autovetores, derivadas, gradiente, probabilidade, Bayes, distribuições e entropia — cada uma aprendida para conferir uma promessa do fornecedor, calculada à mão, conferida em Python e desenhada num gráfico. No fim, a sócia da loja lê o slide 27 e constrói o próprio recomendador.

Código em [`pt/v1/`](pt/v1/). Livro: [https://www.pensarbem.com.br/ai-one-v1](https://www.pensarbem.com.br/ai-one-v1).
### AI One — Volume 2 · Programação e Dados

Python do zero até um pipeline de dados que um auditor consegue rodar de novo, dentro de uma cooperativa de energia solar de Goiás que distribuiu R$ 47 mil de crédito para as pessoas erradas. Tipos, coleções, funções, erros, arquivos, classes e pacotes; NumPy para catorze milhões de leituras; pandas para limpar CPF com e sem ponto, Wh que virou kWh e um dia que começa às 21h; gráficos honestos, reprodutibilidade, Git, testes e complexidade — tudo para a assembleia de sábado, 24 de abril.

Código em [`pt/v2/`](pt/v2/). Livro: [https://www.pensarbem.com.br/ai-one-v2](https://www.pensarbem.com.br/ai-one-v2).
### AI One — Volume 3 · Machine Learning

Machine learning clássico do zero, dentro de uma fintech de microcrédito de Salvador que precisa baixar a inadimplência de 7,9% para 6,5% até 30 de junho ou perde a linha de R$ 15 milhões que financia os empréstimos. Regressão, regressão logística, KNN, Naive Bayes, SVM, árvores, Random Forest, gradient boosting, k-means, PCA e detecção de anomalias, com validação que não se engana, métrica em reais, vazamento caçado, explicação para a cliente recusada e justiça medida por grupo.

Código em [`pt/v3/`](pt/v3/). Livro: [https://www.pensarbem.com.br/ai-one-v3](https://www.pensarbem.com.br/ai-one-v3).
### AI One — Volume 4 · Redes Neurais

Redes neurais desde o primeiro neurônio, dentro da comissão de vestibular de uma universidade estadual do Paraná que precisa ler setecentos e trinta e oito mil dígitos manuscritos sem repetir o desastre do ano anterior: 2,3% de leitura errada e trinta e sete mandados de segurança. Perceptron, XOR, ativações, perdas, grafo computacional, backpropagation à mão, um motor de derivadas em oitenta linhas, MLP em NumPy, otimizadores, inicialização, normalização, regularização e, só então, PyTorch — com calibração, rejeição para revisão humana e uma trilha de auditoria que aguenta o juiz.

Código em [`pt/v4/`](pt/v4/). Livro: [https://www.pensarbem.com.br/ai-one-v4](https://www.pensarbem.com.br/ai-one-v4).
### AI One — Volume 5 · Visão Computacional

Visão computacional com redes convolucionais, dentro de uma agtech das montanhas capixabas cujo aplicativo diz ao produtor se a folha de café tem ferrugem, cercosporiose ou bicho-mineiro — e que confundia doença com sombra, folha girada com outra planta e mesa azul com ferrugem. Convolução à mão, LeNet, AlexNet, VGG e ResNet, aumento de dados, transfer learning, Grad-CAM, detecção com caixas, segmentação com U-Net e a severidade medida em porcentagem da folha, até o dia da validação no campo.

Código em [`pt/v5/`](pt/v5/). Livro: [https://www.pensarbem.com.br/ai-one-v5](https://www.pensarbem.com.br/ai-one-v5).
### AI One — Volume 6 · Sequências e Memória

Redes recorrentes do zero, dentro da Defesa Civil de uma cidade do Vale do Itajaí que evacuou três mil e quatrocentas pessoas por um alarme falso e precisa de um sistema de alerta confiável antes da próxima temporada de chuva. Séries temporais, janelas, RNN, retropropagação no tempo, o gradiente que some, LSTM, GRU, previsão de várias horas, incerteza, eventos extremos, embeddings, classificação de mensagens, redes bidirecionais e encoder-decoder — com a régua de um observador voluntário que mede o rio desde 1983.

Código em [`pt/v6/`](pt/v6/). Livro: [https://www.pensarbem.com.br/ai-one-v6](https://www.pensarbem.com.br/ai-one-v6).
### AI One — Volume 7 · Autoencoders e GANs

Aprendizado generativo do zero, dentro de uma malharia de Nova Friburgo que precisa achar defeitos que ninguém rotulou e lançar uma coleção de estampas novas criadas a partir de um acervo de 1961 — com a designer que desenhou metade dele olhando por cima do ombro. Autoencoders, espaço latente, denoising, detecção de anomalia, VAE e o truque da reparametrização, GAN, DCGAN, GAN condicional, colapso de modo, avaliação de geradores e o teste que descobre a estampa copiada.

Código em [`pt/v7/`](pt/v7/). Livro: [https://www.pensarbem.com.br/ai-one-v7](https://www.pensarbem.com.br/ai-one-v7).
### AI One — Volume 8 · Atenção e Transformers

Atenção e Transformers do zero, dentro de uma startup de Brasília que lê diários oficiais para construtoras e perdeu a licitação de R$ 14 milhões que o maior cliente queria, porque o edital dizia "requalificação viária" e a busca procurava "pavimentação". Atenção sobre o encoder-decoder, consulta, chave e valor, self-attention, várias cabeças, posição, o bloco Transformer, tokenização por BPE, um GPT pequeno treinado do zero, temperatura e hallucination, scaling, BERT, ajuste fino, extração de entidades, busca por significado e uma primeira olhada em modelos multimodais.

Código em [`pt/v8/`](pt/v8/). Livro: [https://www.pensarbem.com.br/ai-one-v8](https://www.pensarbem.com.br/ai-one-v8).

## Próximos volumes

Materiais de código entram neste repositório quando o volume fecha a conferência.

- [Volume 9 · Modelos Generativos Modernos](https://www.pensarbem.com.br/ai-one-v9)
- [Volume 10 · LLMs, do Modelo ao Agente](https://www.pensarbem.com.br/ai-one-v10)
- [Volume 11 · IA em Produção](https://www.pensarbem.com.br/ai-one-v11)
- [Volume 12 · Agentes Conectados](https://www.pensarbem.com.br/ai-one-v12)

## Idiomas

- **Português:** código em `pt/`, documentação neste README.
- **English:** [en/README.md](en/README.md). Quando a edição em inglês tem nomes de arquivo próprios, o código fica em `en/v1`, `en/v2`, …

## Licença

O código deste acervo está sob a licença MIT (Thiago Nogueira / Editora Pensar Bem). O texto, as capas e as artes dos livros são da editora e não entram neste repositório.

— [Editora Pensar Bem](https://www.pensarbem.com.br) · [catálogo de tecnologia](https://www.pensarbem.com.br/tecnologia)
