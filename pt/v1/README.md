# AI One — Volume 1 · Matemática para IA

<p align="center">
  <a href="../../README.md"><img src="https://img.shields.io/badge/PT-Português-009739?style=for-the-badge" alt="Português"></a>
  &nbsp;
  <a href="../../en/v1/README.md"><img src="https://img.shields.io/badge/EN-English-6b7280?style=for-the-badge" alt="English"></a>
</p>


<p align="center">
  <a href="https://www.pensarbem.com.br/ai-one-v1">
    <img src="../../docs/covers/ai-one-v1.png" alt="Capa do livro AI One Volume 1 · Matemática para IA, Editora Pensar Bem" width="260">
  </a>
</p>


<p align="center">
  [![Prévia e compra](https://img.shields.io/badge/Pensar_Bem-prévia_e_compra-009739?style=for-the-badge)](https://www.pensarbem.com.br/ai-one-v1)
  [![Amazon](https://img.shields.io/badge/Amazon-comprar-FF9900?style=for-the-badge)](https://www.amazon.com.br/dp/B0HHX87HW4)
</p>

Código-fonte oficial para acompanhar o livro **AI One: Volume 1 · Matemática para IA**. Exemplos por capítulo, ambiente Docker e o projeto que o livro constrói. O e-book (PDF/EPUB) fica em [https://www.pensarbem.com.br/ai-one-v1](https://www.pensarbem.com.br/ai-one-v1).

A matemática que a inteligência artificial usa, do zero, dentro de uma loja de discos de vinil do Recife que recebeu uma proposta de IA de quarenta e um slides e R$ 186 mil. Funções, logaritmos, vetores, matrizes, autovetores, derivadas, gradiente, probabilidade, Bayes, distribuições e entropia — cada uma aprendida para conferir uma promessa do fornecedor, calculada à mão, conferida em Python e desenhada num gráfico. No fim, a sócia da loja lê o slide 27 e constrói o próprio recomendador.

## Como executar

Abra esta pasta no terminal. Com o Docker instalado e aberto:

```bash
docker build -t ai-one-v1 .
docker run --rm -it -v "${PWD}:/projeto" ai-one-v1 bash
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
| `00-antes-de-comecar` | `ola.py`, `Dockerfile` |
| `02-a-calculadora-que-obedece` | `pedido.py`, `pedido2.py`, `diferenca.py` |
| `03-receitas-com-nome` | `frete.py`, `tabela_frete.py`, `grafico_frete.py`, `grafico_degraus.py`, `tabela_compactos.py`, `tres_quilos.py`, `frete_por_disco.py` |
| `04-a-reta-do-preco` | `reta.py`, `tabela_reta.py`, `etiquetas.py`, `repasse.py`, `dois_pontos.py` |
| `05-o-disco-que-dobra-de-preco` | `valorizacao.py`, `dobra.py`, `numero_e.py`, `reedicao.py`, `paebiru.py`, `reedicao2.py`, `soma_infinita.py` |
| `06-decibeis-oitavas-e-outros-logaritmos` | `escala_log.py`, `meses_exatos.py` |
| `07-funcoes-que-dizem-sim-ou-nao` | `sigmoide.py`, `curvas.py`, `simetria.py`, `logit.py` |
| `08-um-disco-tem-seis-numeros` | `catalogo.csv`, `catalogo.py`, `vetores.py`, `operacoes.py`, `lista_beto.py`, `setas.py`, `baile_piano.py`, `lista_domingo.py`, `diferenca_discos.py` |
| `09-quanto-um-disco-parece-com-outro` | `distancias.py`, `catalogo.csv`, `vizinhos.py`, `culpado.py`, `normaliza.py`, `vizinhos_normalizados.py`, `confere_distancia.py`, `vizinhos_manhattan.py`, `ponderada.py` |
| `10-o-angulo-entre-dois-gostos` | `clientes.csv`, `clientes.py`, `similaridade.py`, `parecidos_lindalva.py`, `angulos.py`, `unitarios.py` |
| `11-a-tabela-que-e-uma-matriz` | `matriz.py`, `reedicao_email.py`, `totais.py`, `tamanho_loja.py`, `reedicao_jazz.py`, `proporcoes.py` |
| `12-multiplicar-matrizes-e-encadear-transformacoes` | `matriz.py`, `casinha.py`, `transforma.py`, `rotacao.py` |
| `13-tres-dimensoes-latentes` | `notas.csv`, `fatores.py`, `parametros.py`, `so_media.py` |
| `14-as-direcoes-que-nao-giram` | `potencia.py`, `nuvem.csv`, `direcao_gosto.py`, `passo_a_passo.py`, `segunda_direcao.py` |
| `15-quanto-muda-quando-muda-um-pouco` | `demanda.py`, `derivada_numerica.py`, `tangente.py`, `derivada_exponencial.py` |
| `16-regras-para-nao-calcular-limite-toda-vez` | `regras.py`, `derivada_sigmoide.py` |
| `17-o-preco-que-maximiza-a-receita` | `lucro.py`, `melhor_preco.py`, `custo_45.py`, `com_limite.py` |
| `18-varias-alavancas-ao-mesmo-tempo` | `duas_alavancas.py`, `mapa.py`, `busca_topo.py` |
| `19-descendo-a-ladeira-no-escuro` | `descida.py`, `descida_loja.py`, `eta_meio.py`, `eta_quatro.py`, `limite_eta.py` |
| `20-somar-muitos-pedacinhos` | `promocao.py`, `integral.py`, `retangulos.py`, `quinze_minutos.py` |
| `21-cara-ou-coroa-na-vitrine` | `simula.py`, `frequencia.py`, `os_tres.py`, `mil_sabados.py`, `amigos.py` |
| `22-quem-comprou-alceu-tambem-comprou` | `bayes.py`, `meio_a_meio.py` |
| `23-media-mediana-e-o-disco-de-nove-mil-reais` | `gerar_balcao.py`, `resumo.py`, `dezembro.py`, `padroniza.py` |
| `24-o-formato-do-acaso` | `distribuicoes.py`, `sextas.py`, `dias.py`, `com_anuncio.py`, `um_desvio.py` |
| `25-quanto-vale-um-lote-de-quatro-mil-discos` | `acervo.py`, `amostra.py`, `confere_faixa.py`, `tamanhos.py`, `sem_estante.py` |
| `26-surpresa-se-mede-em-bits` | `informacao.py`, `curva.py`, `previsoes.py`, `compara.py`, `chute.py`, `calibra.py` |
| `27-o-asteroide-que-sumiu-atras-do-sol` | `vendidos.py`, `minimos.py`, `ajuste.py`, `medias.py`, `centraliza.py` |
| `28-um-recomendador-de-bolso` | `loja.py`, `recomenda.py`, `cliente.py`, `avalia.py`, `em_n.py` |
| `29-fatorando-o-gosto` | `fatoracao.py`, `treina.py`, `mapa.py`, `regulariza.py` |
| `30-o-slide-27` | `slide27.py`, `tres_versoes.py`, `jazzista.py` |


Se um arquivo aparece em mais de um capítulo, a pasta de cada capítulo guarda a versão daquele ponto do livro.

## Comprar o livro

- Página e prévia: [https://www.pensarbem.com.br/ai-one-v1](https://www.pensarbem.com.br/ai-one-v1)
- Catálogo de tecnologia: [https://www.pensarbem.com.br/tecnologia](https://www.pensarbem.com.br/tecnologia)
- Amazon: [https://www.amazon.com.br/dp/B0HHX87HW4](https://www.amazon.com.br/dp/B0HHX87HW4)

Série completa: [README da série](../../README.md).

Fonte: Editora Pensar Bem · https://www.pensarbem.com.br
