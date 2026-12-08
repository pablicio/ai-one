# AI One — Volume 3 · Machine Learning

<p align="center">
  <a href="../../README.md"><img src="https://img.shields.io/badge/PT-Português-009739?style=for-the-badge" alt="Português"></a>
  &nbsp;
  <a href="../../en/v3/README.md"><img src="https://img.shields.io/badge/EN-English-6b7280?style=for-the-badge" alt="English"></a>
</p>


<p align="center">
  <a href="https://www.pensarbem.com.br/ai-one-v3">
    <img src="../../docs/covers/ai-one-v3.png" alt="Capa do livro AI One Volume 3 · Machine Learning, Editora Pensar Bem" width="260">
  </a>
</p>


<p align="center">
  [![Prévia e compra](https://img.shields.io/badge/Pensar_Bem-prévia_e_compra-009739?style=for-the-badge)](https://www.pensarbem.com.br/ai-one-v3)
  [![Amazon](https://img.shields.io/badge/Amazon-comprar-FF9900?style=for-the-badge)](https://www.amazon.com.br/dp/B0HG5QHF5T)
</p>

Código-fonte oficial para acompanhar o livro **AI One: Volume 3 · Machine Learning**. Exemplos por capítulo, ambiente Docker e o projeto que o livro constrói. O e-book (PDF/EPUB) fica em [https://www.pensarbem.com.br/ai-one-v3](https://www.pensarbem.com.br/ai-one-v3).

Machine learning clássico do zero, dentro de uma fintech de microcrédito de Salvador que precisa baixar a inadimplência de 7,9% para 6,5% até 30 de junho ou perde a linha de R$ 15 milhões que financia os empréstimos. Regressão, regressão logística, KNN, Naive Bayes, SVM, árvores, Random Forest, gradient boosting, k-means, PCA e detecção de anomalias, com validação que não se engana, métrica em reais, vazamento caçado, explicação para a cliente recusada e justiça medida por grupo.

## Como executar

Abra esta pasta no terminal. Com o Docker instalado e aberto:

```bash
docker build -t ai-one-v3 .
docker run --rm -it -v "${PWD}:/projeto" ai-one-v3 bash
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
| `00-antes-de-comecar` | `ola.py`, `requirements.txt`, `Dockerfile`, `versoes.py` |
| `01-sete-virgula-sete-por-cento` | `regra_jussara.py`, `regra_2024.py`, `por_regra.py`, `por_agente.py` |
| `02-antes-do-modelo-a-pergunta` | `risco/__init__.py`, `risco/alvo.py`, `alvo_tabela.py`, `safras.py` |
| `04-o-modelo-que-chuta-a-media` | `visitas.py`, `modelo_do_icaro.py`, `treino_teste.py`, `mediana.py`, `sementes.py` |
| `05-quanto-a-costureira-fatura` | `uma_reta.py`, `varias_colunas.py`, `dona_cida.py` |
| `06-colunas-que-nao-sao-numeros` | `visitas.py`, `pipeline_faturamento.py`, `cliente_novo.py`, `sem_um_grupo.py`, `ordinal.py` |
| `07-retas-demais` | `polinomios.py`, `curva_validacao.py`, `trezentos.py`, `variancia.py`, `mais_dados.py` |
| `08-freio-no-coeficiente` | `ridge_a_mao.py`, `freio.py`, `caminhos.py`, `variancia_ridge.py`, `sobreviventes.py` |
| `09-sim-ou-nao-com-probabilidade` | `risco/dados.py`, `logistica_a_mao.py`, `primeiro_modelo.py`, `dona_cida_risco.py`, `perda_validacao.py`, `mais_colunas.py` |
| `10-noventa-por-cento-aprovando-todo-mundo` | `risco/modelos.py`, `aprova_todo_mundo.py`, `precisao_revocacao.py`, `cortes.py` |
| `11-onde-cortar` | `risco/lucro.py`, `curva_lucro.py`, `roc.py`, `margem.py`, `inadimplencia_corte.py` |
| `12-a-probabilidade-que-mente` | `confiabilidade.py`, `calibra.py`, `auc_calibrada.py` |
| `13-um-teste-so-e-sorte` | `sementes.py`, `validacao_cruzada.py`, `no_tempo.py`, `por_cliente.py`, `lado_a_lado.py` |
| `14-a-variavel-que-sabia-o-futuro` | `vaza.py`, `noventa_e_nove.py`, `caca.py`, `ruido.py`, `saldo.py`, `producao.py` |
| `15-os-vizinhos-da-dona-cida` | `vizinhos_cida.py`, `escolhe_k.py`, `maldicao.py`, `distancias.py` |
| `16-probabilidade-ingenua` | `finalidades.py`, `bayes_a_mao.py`, `frases_novas.py`, `finalidade_risco.py`, `palavras_fortes.py`, `com_finalidade.py` |
| `17-a-margem-mais-larga` | `margem.py`, `idade_risco.py`, `fronteiras.py`, `desenha_fronteiras.py`, `valor_de_c.py` |
| `18-perguntas-em-sequencia` | `gini.py`, `arvore_rasa.py`, `arvore_contra_regra.py`, `profundidade.py`, `folha_minima.py` |
| `19-uma-floresta-que-discorda` | `arvores_da_cida.py`, `floresta.py`, `importancias.py`, `quantas_arvores.py` |
| `20-arvores-que-corrigem-as-anteriores` | `boosting_a_mao.py`, `risco/modelos.py`, `boosting.py`, `taxa.py`, `com_finalidade.py` |
| `21-ajustar-botoes-sem-trapacear` | `botoes.py`, `risco/finalidade.py`, `risco/dados.py`, `a_busca_do_icaro.py`, `busca_honesta.py`, `grade.py` |
| `22-clientes-que-se-parecem` | `atrasos.py`, `kmeans_a_mao.py`, `quantos_grupos.py`, `perfis.py`, `sem_escala.py` |
| `23-vinte-e-tres-colunas-em-duas` | `larga.py`, `pca_a_mao.py`, `componentes.py`, `mapa.py`, `quantos_componentes.py` |
| `24-a-conta-que-nao-se-parece-com-nenhuma` | `recentes.py`, `isolamento.py`, `com_telefone.py`, `distancia.py`, `sem_telefone.py` |
| `25-por-que-o-modelo-recusou-a-dona-cida` | `pedido_da_cida.py`, `por_que_recusou.py`, `risco/campeao.py`, `importancia_global.py`, `dependencia.py`, `risco/explica.py`, `e_se.py`, `o_que_mudaria.py`, `golpe_e_se.py` |
| `26-justo-para-quem` | `regioes.py`, `por_regiao.py`, `prefixo.py`, `com_prefixo.py`, `um_corte_por_regiao.py` |
| `27-pouco-inadimplente-muito-problema` | `precoce.py`, `ignora.py`, `remedios.py`, `limiar.py`, `corrige.py` |
| `28-o-modelo-vira-um-arquivo` | `inspeciona.py`, `o_que_o_pickle_importa.py`, `salva.py`, `carrega.py`, `cartao.py` |
| `29-o-mundo-muda-depois-do-deploy` | `risco/monitor.py`, `em_producao.py`, `psi_semanal.py`, `psi_por_coluna.py`, `o_que_se_sabe.py`, `psi_do_acaso.py` |
| `30-a-reuniao-com-o-atlantico-sul` | `politicas.py`, `fora_do_tempo.py`, `por_mes.py`, `intervalo.py`, `por_produto.py` |
| `31-trinta-de-junho` | `concedidos.py`, `fechamento.py`, `safras.py`, `sem_recusar.py`, `golpe_no_covenant.py` |
| `a3-o-gerador-da-carteira` | `confere_dados.py`, `dados/mundo.py`, `dados/textos.py`, `dados/carteira.py`, `dados/cobranca.py`, `dados/gerar_carteira.py`, `dados/gerar_producao.py` |


Se um arquivo aparece em mais de um capítulo, a pasta de cada capítulo guarda a versão daquele ponto do livro.

## Comprar o livro

- Página e prévia: [https://www.pensarbem.com.br/ai-one-v3](https://www.pensarbem.com.br/ai-one-v3)
- Catálogo de tecnologia: [https://www.pensarbem.com.br/tecnologia](https://www.pensarbem.com.br/tecnologia)
- Amazon: [https://www.amazon.com.br/dp/B0HG5QHF5T](https://www.amazon.com.br/dp/B0HG5QHF5T)

Série completa: [README da série](../../README.md).

Fonte: Editora Pensar Bem · https://www.pensarbem.com.br
