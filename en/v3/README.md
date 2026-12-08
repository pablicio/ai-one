# AI One — Volume 3 · Machine Learning

<p align="center">
  <a href="../../README.md"><img src="https://img.shields.io/badge/PT-Português-6b7280?style=for-the-badge" alt="Português"></a>
  &nbsp;
  <a href="../../en/README.md"><img src="https://img.shields.io/badge/EN-English-1D4ED8?style=for-the-badge" alt="English"></a>
</p>


<p align="center">
  <a href="https://www.pensarbem.com.br/ai-one-v3">
    <img src="../../docs/covers/ai-one-v3-en.png" alt="Cover of AI One Volume 3 · Machine Learning, Editora Pensar Bem" width="260">
  </a>
</p>


<p align="center">
  [![Preview and buy](https://img.shields.io/badge/Pensar_Bem-preview-009739?style=for-the-badge)](https://www.pensarbem.com.br/ai-one-v3)
  [![Amazon](https://img.shields.io/badge/Amazon-buy-FF9900?style=for-the-badge)](https://www.amazon.com.br/dp/B0HG5QHF5T)
  [![Portuguese edition](https://img.shields.io/badge/Edição-português-009739?style=for-the-badge)](https://www.pensarbem.com.br/ai-one-v3)
</p>

Official companion source for **AI One: Volume 3 · Machine Learning**. Chapter examples, a Docker environment and the project the book builds. The e-book itself lives at [https://www.pensarbem.com.br/ai-one-v3](https://www.pensarbem.com.br/ai-one-v3).

Classical machine learning from scratch, inside a New Orleans microlending fintech that has to bring the default rate from 7.9% to 6.5% by June 30 or lose the $15 million line that funds the loans. Regression, logistic regression, KNN, Naive Bayes, SVM, trees, Random Forest, gradient boosting, k-means, PCA and anomaly detection, with validation that does not fool itself, a metric in dollars, leakage hunted down, an explanation for the customer who was refused and fairness measured by group.

## How to run

Open this folder in a terminal. With Docker installed and running:

```bash
docker build -t ai-one-v3-en .
docker run --rm -it -v "${PWD}:/projeto" ai-one-v3-en bash
```

In PowerShell the volume is `"${PWD}:/projeto"`.

Each chapter has a folder under `chapters/` (English edition) or `capitulos/` (shared tree). Start here:

`capitulos/00-before-you-start/hello.py`

## What is in this volume

- chapter folders — one file per example, in book order
- `Dockerfile` — pinned versions so the output on the page is the output you get
- a final project when the volume ships a full system

### Files by chapter

| Chapter | Files |
|---|---|
| `00-before-you-start` | `Dockerfile`, `hello.py`, `requirements.txt`, `versions.py` |
| `01-seven-point-seven-percent` | `by_agent.py`, `by_rule.py`, `jussara_rule.py`, `rule_2024.py` |
| `02-before-the-model-the-question` | `risk/__init__.py`, `risk/target.py`, `target_table.py`, `vintages.py` |
| `04-the-model-that-guesses-the-mean` | `icaros_model.py`, `median.py`, `seeds.py`, `train_test.py`, `visits.py` |
| `05-how-much-the-seamstress-takes-in` | `ms_cida.py`, `one_line.py`, `several_columns.py` |
| `06-columns-that-are-not-numbers` | `new_customer.py`, `ordinal.py`, `revenue_pipeline.py`, `visits.py`, `without_one_group.py` |
| `07-too-many-lines` | `more_data.py`, `polynomials.py`, `three_hundred.py`, `validation_curve.py`, `variance.py` |
| `08-a-brake-on-the-coefficient` | `brake.py`, `paths.py`, `ridge_by_hand.py`, `ridge_variance.py`, `survivors.py` |
| `09-yes-or-no-with-probability` | `first_model.py`, `logistic_by_hand.py`, `more_columns.py`, `ms_cida_risk.py`, `risk/data.py`, `validation_loss.py` |
| `10-ninety-percent-by-approving-everyone` | `approve_everyone.py`, `cutoffs.py`, `precision_recall.py`, `risk/models.py` |
| `11-where-to-cut` | `cutoff_default.py`, `margin.py`, `profit_curve.py`, `risk/profit.py`, `roc.py` |
| `12-the-probability-that-lies` | `calibrate.py`, `calibrated_auc.py`, `reliability.py` |
| `13-a-single-test-is-luck` | `by_customer.py`, `cross_validation.py`, `in_time.py`, `seeds.py`, `side_by_side.py` |
| `14-the-variable-that-knew-the-future` | `balance.py`, `hunt.py`, `leaks.py`, `ninety_nine.py`, `noise.py`, `production.py` |
| `15-ms-ritas-neighbors` | `choose_k.py`, `cida_neighbors.py`, `curse.py`, `distances.py` |
| `16-naive-probability` | `bayes_by_hand.py`, `new_sentences.py`, `purpose_risk.py`, `purposes.py`, `strong_words.py`, `with_purpose.py` |
| `17-the-widest-margin` | `age_risk.py`, `draw_frontiers.py`, `frontiers.py`, `margin.py`, `value_of_c.py` |
| `18-questions-in-sequence` | `depth.py`, `gini.py`, `min_leaf.py`, `shallow_tree.py`, `tree_against_rule.py` |
| `19-a-forest-that-disagrees` | `cidas_trees.py`, `forest.py`, `how_many_trees.py`, `importances.py` |
| `20-trees-that-correct-the-previous-ones` | `boosting.py`, `boosting_by_hand.py`, `rate.py`, `risk/models.py`, `with_purpose.py` |
| `21-tuning-knobs-without-cheating` | `grid.py`, `honest_search.py`, `icaros_search.py`, `knobs.py`, `risk/data.py`, `risk/purpose.py` |
| `22-customers-who-look-alike` | `delinquencies.py`, `how_many_groups.py`, `kmeans_by_hand.py`, `profiles.py`, `without_scale.py` |
| `23-twenty-three-columns-in-two` | `components.py`, `how_many_components.py`, `map.py`, `pca_by_hand.py`, `wide.py` |
| `24-the-account-that-looks-like-none` | `distance.py`, `isolation.py`, `recent.py`, `with_phone.py`, `without_phone.py` |
| `25-why-the-model-refused-ms-rita` | `dependence.py`, `global_importance.py`, `ms_cida_application.py`, `risk/champion.py`, `risk/explain.py`, `scam_what_if.py`, `what_if.py`, `what_would_change.py`, `why_refused.py` |
| `26-fair-for-whom` | `by_region.py`, `one_cut_per_region.py`, `prefix.py`, `regions.py`, `with_prefix.py` |
| `27-few-defaulters-a-lot-of-trouble` | `correct.py`, `early.py`, `ignores.py`, `remedies.py`, `threshold.py` |
| `28-the-model-becomes-a-file` | `card.py`, `inspect_pickle.py`, `load.py`, `save.py`, `what_the_pickle_imports.py` |
| `29-the-world-changes-after-deploy` | `chance_psi.py`, `in_production.py`, `psi_by_column.py`, `risk/monitor.py`, `weekly_psi.py`, `what_is_known.py` |
| `30-the-meeting-with-south-atlantic` | `by_month.py`, `by_product.py`, `interval.py`, `out_of_time.py`, `policies.py` |
| `31-june-thirtieth` | `close.py`, `originated.py`, `scam_in_the_covenant.py`, `vintages.py`, `without_refusing.py` |
| `a3-the-book-generator` | `check_data.py`, `data/collecting.py`, `data/generate_portfolio.py`, `data/generate_production.py`, `data/portfolio.py`, `data/texts.py`, `data/world.py` |


If a file appears in more than one chapter, each chapter folder keeps the version from that point in the book.

## Buy the book

- Preview: [https://www.pensarbem.com.br/ai-one-v3](https://www.pensarbem.com.br/ai-one-v3)
- Technology catalog: [https://www.pensarbem.com.br/tecnologia](https://www.pensarbem.com.br/tecnologia)
- Amazon: [https://www.amazon.com.br/dp/B0HG5QHF5T](https://www.amazon.com.br/dp/B0HG5QHF5T)

Full series: [series README](../README.md).

Source: Editora Pensar Bem · https://www.pensarbem.com.br
