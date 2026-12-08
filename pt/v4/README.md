# AI One — Volume 4 · Redes Neurais

<p align="center">
  <a href="../../README.md"><img src="https://img.shields.io/badge/PT-Português-009739?style=for-the-badge" alt="Português"></a>
  &nbsp;
  <a href="../../en/v4/README.md"><img src="https://img.shields.io/badge/EN-English-6b7280?style=for-the-badge" alt="English"></a>
</p>


<p align="center">
  <a href="https://www.pensarbem.com.br/ai-one-v4">
    <img src="../../docs/covers/ai-one-v4.png" alt="Capa do livro AI One Volume 4 · Redes Neurais, Editora Pensar Bem" width="260">
  </a>
</p>


<p align="center">
  [![Prévia e compra](https://img.shields.io/badge/Pensar_Bem-prévia_e_compra-009739?style=for-the-badge)](https://www.pensarbem.com.br/ai-one-v4)
  [![Amazon](https://img.shields.io/badge/Amazon-comprar-FF9900?style=for-the-badge)](https://www.amazon.com.br/dp/B0HBLRTW8H)
</p>

Código-fonte oficial para acompanhar o livro **AI One: Volume 4 · Redes Neurais**. Exemplos por capítulo, ambiente Docker e o projeto que o livro constrói. O e-book (PDF/EPUB) fica em [https://www.pensarbem.com.br/ai-one-v4](https://www.pensarbem.com.br/ai-one-v4).

Redes neurais desde o primeiro neurônio, dentro da comissão de vestibular de uma universidade estadual do Paraná que precisa ler setecentos e trinta e oito mil dígitos manuscritos sem repetir o desastre do ano anterior: 2,3% de leitura errada e trinta e sete mandados de segurança. Perceptron, XOR, ativações, perdas, grafo computacional, backpropagation à mão, um motor de derivadas em oitenta linhas, MLP em NumPy, otimizadores, inicialização, normalização, regularização e, só então, PyTorch — com calibração, rejeição para revisão humana e uma trilha de auditoria que aguenta o juiz.

## Como executar

Abra esta pasta no terminal. Com o Docker instalado e aberto:

```bash
docker build -t ai-one-v4 .
docker run --rm -it -v "${PWD}:/projeto" ai-one-v4 bash
```

No PowerShell o volume é `"${PWD}:/projeto"`.

Cada capítulo do livro tem uma pasta em `capitulos/` (ou o equivalente deste volume). Entre na pasta do capítulo que está lendo e rode o arquivo. O primeiro é:

`capitulos/00-antes-de-comecar/ola.py`

## O que tem neste volume

- `capitulos/` — um arquivo por exemplo, na ordem do livro
- `Dockerfile` — versões fixadas para repetir a saída da página
- projeto final, quando o volume fecha um sistema (`projeto-final/`, `projeto/` ou equivalente)

### Arquivos por capítulo

| Capítulo | Arquivos |
|---|---|
| `00-antes-de-comecar` | `ola.py`, `requirements.txt`, `Dockerfile`, `versoes.py`, `dados/baixar_mnist.py`, `mnist.py`, `desenha.py` |
| `01-dois-virgula-tres-por-cento` | `mostra_digito.py`, `medias.py`, `centroide.py` |
| `02-uma-ideia-de-1943` | `neuronio_1943.py` |
| `03-o-perceptron-decide` | `perceptron.py`, `desenha_pesos.py`, `tres_e_oito.py` |
| `04-o-xor-que-parou-a-pesquisa` | `xor_perceptron.py`, `xor_a_mao.py`, `xor_espacos.py` |
| `05-funcoes-que-dobram-o-espaco` | `tres_lineares.py`, `ativacoes.py`, `xor_relu.py` |
| `06-quanto-o-modelo-errou` | `softmax_ingenua.py`, `perdas.py`, `estavel.py`, `compara_perdas.py` |
| `07-uma-conta-vira-um-grafo` | `grafo.py` |
| `08-backpropagation-a-mao` | `backprop_a_mao.py` |
| `09-um-motor-de-derivadas-em-oitenta-linhas` | `motor/__init__.py`, `motor/valor.py`, `motor/rede.py`, `pontos.py`, `treina_pontos.py` |
| `10-de-escalares-para-matrizes` | `numpy_mlp/__init__.py`, `numpy_mlp/camadas.py`, `confere_matricial.py`, `tempo.py` |
| `11-descer-a-ladeira-com-pressa` | `numpy_mlp/dados.py`, `numpy_mlp/otimizadores.py`, `numpy_mlp/treino.py`, `mlp.py`, `tamanho_do_lote.py` |
| `12-momento-e-adam` | `numpy_mlp/otimizadores.py`, `vale.py`, `compara_otimizadores.py` |
| `13-o-passo-certo` | `passo_grande.py`, `faixa_de_taxa.py`, `agenda.py`, `taxa_pequena.py` |
| `14-comecar-do-jeito-certo` | `pesos_iguais.py`, `numpy_mlp/camadas.py`, `sinal_profundo.py`, `dez_camadas.py` |
| `15-normalizar-no-meio-do-caminho` | `numpy_mlp/camadas.py`, `confere_norm.py`, `com_e_sem.py`, `esqueceu.py` |
| `16-decorar-nao-e-aprender` | `numpy_mlp/camadas.py`, `numpy_mlp/otimizadores.py`, `numpy_mlp/aumento.py`, `numpy_mlp/treino.py`, `regulariza.py` |
| `17-tensores-e-o-mesmo-motor-industrial` | `tensores.py`, `mesmo_grafo.py`, `precisao.py` |
| `18-a-rede-vira-um-modulo` | `leitora/__init__.py`, `leitora/modelo.py`, `treina_torch.py` |
| `19-dados-que-chegam-em-lotes` | `leitora/recorte.py`, `leitora/dados.py`, `lotes.py`, `trabalhadores.py` |
| `20-o-laco-de-treino-que-a-joana-copiou` | `leitora/modelo.py`, `copiado.py`, `leitora/treino.py`, `reprodutivel.py`, `retoma.py` |
| `21-onde-a-rede-erra` | `leitora/carrega.py`, `treina_leitora.py`, `onde_erra.py`, `galeria.py` |
| `22-a-rede-tem-certeza-demais` | `leitora/calibra.py`, `confiabilidade.py`, `calibracao.py` |
| `23-quando-nao-ler` | `leitora/decide.py`, `cobertura.py`, `custo.py` |
| `24-digitos-da-casa` | `ajuste_fino.py`, `de_novo.py`, `leitora/decide.py` |
| `25-tres-digitos-numa-caixa` | `leitora/resposta.py`, `le_cartoes.py` |
| `26-a-rede-contra-a-arvore` | `gera_abstencao.py`, `rede_contra_arvore.py` |
| `27-auditavel` | `leitora/auditoria.py`, `audita.py`, `contestacao.py` |
| `28-a-noite-de-leitura` | `dados/inverno.py`, `leitora/noite.py`, `vazao.py`, `noite.py` |
| `29-trinta-de-julho` | `sabado.py`, `embaralha.py` |
| `a1-as-derivadas-do-livro` | `confere_derivadas.py` |
| `a2-pytorch-de-bolso` | `equivalencias.py` |
| `a3-o-gerador-dos-cartoes` | `confere_cartoes.py`, `dados/tracos.py`, `dados/desenho.py`, `dados/formulario.py`, `dados/gerar_formularios.py` |


Se um arquivo aparece em mais de um capítulo, a pasta de cada capítulo guarda a versão daquele ponto do livro.

## Comprar o livro

- Página e prévia: [https://www.pensarbem.com.br/ai-one-v4](https://www.pensarbem.com.br/ai-one-v4)
- Catálogo de tecnologia: [https://www.pensarbem.com.br/tecnologia](https://www.pensarbem.com.br/tecnologia)
- Amazon: [https://www.amazon.com.br/dp/B0HBLRTW8H](https://www.amazon.com.br/dp/B0HBLRTW8H)

Série completa: [README da série](../../README.md).

Fonte: Editora Pensar Bem · https://www.pensarbem.com.br
