# AI One — Volume 4 · Redes Neurais

<p align="center">
  <a href="../../README.md"><img src="https://img.shields.io/badge/PT-Português-009739?style=for-the-badge" alt="Português"></a>
  &nbsp;
  <a href="../../en/README.md"><img src="https://img.shields.io/badge/EN-English-6b7280?style=for-the-badge" alt="English"></a>
</p>

<p align="center">
  <a href="https://www.pensarbem.com.br/ai-one-v4"><img src="../../docs/covers/ai-one-v4.png" alt="Capa Volume 4 · Redes Neurais" width="220"></a>
</p>

<p align="center">
  [![Prévia e compra](https://img.shields.io/badge/Pensar_Bem-prévia_e_compra-009739?style=for-the-badge)](https://www.pensarbem.com.br/ai-one-v4)
  [![Amazon](https://img.shields.io/badge/Amazon-comprar-FF9900?style=for-the-badge)](https://www.amazon.com.br/dp/B0HBLRTW8H)
</p>

Vestibular em Guarapuava. Rede que lê a resposta manuscrita: perceptron, MLP, backprop, PyTorch, o laço de treino — e a auditoria de quem foi prejudicado pelo OCR '99,9%'.

```mermaid
flowchart LR
  IMG[Resposta manuscrita] --> MLP[MLP]
  MLP --> BP[Backprop]
  BP --> TORCH[PyTorch]
```


Cada pasta em `capitulos/` é o programa daquele capítulo, conferido contra a saída da página. Quando o volume tem gerador de dados ou projeto, ele está em `projeto/`.

## Como acompanhar o livro

O e-book ensina; esta pasta deixa o programa rodando. Entre em `.`, construa a imagem e abra um terminal nela. Cada capítulo do livro tem uma pasta de exemplos — a versão do arquivo **naquele ponto da história**, não a versão final.

```bash
cd .
docker build -t livro .
docker run --rm -it -v "${PWD}:/projeto" livro bash
```

No PowerShell o volume é `"${PWD}:/projeto"`. O projeto final, quando existe, é o sistema inteiro no estado do último capítulo — útil para ver o desenho completo depois de ter construído as peças.


## Com quem este livro conversa

- **[Série AI One](../../README.md)** — a escada completa, volume a volume
- **[Python One](../../../python-one/)** — a linguagem que os volumes 2 em diante assumem
