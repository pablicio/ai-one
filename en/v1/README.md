# AI One — Volume 1 · Mathematics for AI

<p align="center">
  <a href="../../README.md"><img src="https://img.shields.io/badge/PT-Português-6b7280?style=for-the-badge" alt="Português"></a>
  &nbsp;
  <a href="../../en/README.md"><img src="https://img.shields.io/badge/EN-English-1D4ED8?style=for-the-badge" alt="English"></a>
</p>


<p align="center">
  <a href="https://www.pensarbem.com.br/ai-one-v1">
    <img src="../../docs/covers/ai-one-v1-en.png" alt="Cover of AI One Volume 1 · Mathematics for AI, Editora Pensar Bem" width="260">
  </a>
</p>


<p align="center">
  [![Preview and buy](https://img.shields.io/badge/Pensar_Bem-preview-009739?style=for-the-badge)](https://www.pensarbem.com.br/ai-one-v1)
  [![Amazon](https://img.shields.io/badge/Amazon-buy-FF9900?style=for-the-badge)](https://www.amazon.com.br/dp/B0HHX87HW4)
  [![Portuguese edition](https://img.shields.io/badge/Edição-português-009739?style=for-the-badge)](https://www.pensarbem.com.br/ai-one-v1)
</p>

Official companion source for **AI One: Volume 1 · Mathematics for AI**. Chapter examples, a Docker environment and the project the book builds. The e-book itself lives at [https://www.pensarbem.com.br/ai-one-v1](https://www.pensarbem.com.br/ai-one-v1).

The mathematics that artificial intelligence actually uses, from scratch, inside a New Orleans vinyl shop that was handed a forty-one-slide AI proposal for $186,000. Functions, logarithms, vectors, matrices, eigenvectors, derivatives, gradient, probability, Bayes, distributions and entropy — each one learned in order to check a vendor's promise, calculated by hand, checked in Python and drawn as a graph. At the end, the shop's partner reads slide 27 and builds the recommender herself.

## How to run

Open this folder in a terminal. With Docker installed and running:

```bash
docker build -t ai-one-v1-en .
docker run --rm -it -v "${PWD}:/projeto" ai-one-v1-en bash
```

In PowerShell the volume is `"${PWD}:/projeto"`.

Each chapter has a folder under `chapters/` (English edition) or `capitulos/` (shared tree). Start here:

`capitulos/00-before-you-begin/hello.py`

## What is in this volume

- chapter folders — one file per example, in book order
- `Dockerfile` — pinned versions so the output on the page is the output you get
- a final project when the volume ships a full system

### Files by chapter

| Chapter | Files |
|---|---|
| `00-before-you-begin` | `Dockerfile`, `hello.py` |
| `02-the-calculator-that-does-as-it-is-told` | `difference.py`, `order.py`, `order2.py` |
| `03-recipes-with-a-name` | `compact_table.py`, `shipping.py`, `shipping_chart.py`, `shipping_per_record.py`, `shipping_steps.py`, `shipping_table.py`, `three_kilos.py` |
| `04-the-price-line` | `line.py`, `line_table.py`, `payout.py`, `tags.py`, `two_points.py` |
| `05-the-record-that-doubles-in-price` | `appreciation.py`, `doubling.py`, `infinite_sum.py`, `number_e.py`, `paebiru.py`, `reissue.py`, `reissue2.py` |
| `06-decibels-octaves-and-other-logarithms` | `exact_months.py`, `log_scale.py` |
| `07-functions-that-say-yes-or-no` | `curves.py`, `logit.py`, `sigmoid.py`, `symmetry.py` |
| `08-a-record-has-six-numbers` | `arrows.py`, `beto_list.py`, `catalog.csv`, `catalog.py`, `dance_piano.py`, `operations.py`, `record_difference.py`, `sunday_list.py`, `vectors.py` |
| `09-how-much-one-record-is-like-another` | `catalog.csv`, `check_distance.py`, `culprit.py`, `distances.py`, `manhattan_neighbors.py`, `neighbors.py`, `normalize.py`, `normalized_neighbors.py`, `weighted.py` |
| `10-the-angle-between-two-tastes` | `angles.py`, `customers.csv`, `customers.py`, `similar_to_lindalva.py`, `similarity.py`, `unit_vectors.py` |
| `11-the-table-that-is-a-matrix` | `jazz_reissue.py`, `matrix.py`, `proportions.py`, `reissue_email.py`, `shop_size.py`, `totals.py` |
| `12-multiplying-matrices-is-chaining-transformations` | `house.py`, `matrix.py`, `rotation.py`, `transform.py` |
| `13-three-latent-dimensions` | `factors.py`, `mean_only.py`, `parameters.py`, `ratings.csv` |
| `14-the-directions-that-do-not-rotate` | `cloud.csv`, `power.py`, `second_direction.py`, `step_by_step.py`, `taste_direction.py` |
| `15-how-much-it-changes-when-it-changes-a-little` | `demand.py`, `exponential_derivative.py`, `numeric_derivative.py`, `tangent.py` |
| `16-rules-so-you-dont-have-to-take-a-limit-every-time` | `rules.py`, `sigmoid_derivative.py` |
| `17-the-price-that-maximizes-revenue` | `best_price.py`, `cost_45.py`, `profit.py`, `with_limit.py` |
| `18-several-levers-at-the-same-time` | `map.py`, `search_peak.py`, `two_levers.py` |
| `19-walking-down-the-hill-in-the-dark` | `descent.py`, `eta_four.py`, `eta_half.py`, `eta_limit.py`, `shop_descent.py` |
| `20-adding-up-a-lot-of-little-pieces` | `fifteen_minutes.py`, `integral.py`, `promo.py`, `rectangles.py` |
| `21-heads-or-tails-in-the-window` | `all_three.py`, `frequency.py`, `friends.py`, `simulate.py`, `thousand_saturdays.py` |
| `22-who-bought-irma-also-bought` | `bayes.py`, `fifty_fifty.py` |
| `23-mean-median-and-the-nine-thousand-dollar-record` | `december.py`, `generate_counter.py`, `standardize.py`, `summary.py` |
| `24-the-shape-of-chance` | `days.py`, `distributions.py`, `fridays.py`, `one_std.py`, `with_ads.py` |
| `25-what-a-lot-of-four-thousand-records-is-worth` | `check_range.py`, `collection.py`, `sample.py`, `sizes.py`, `without_cabinet.py` |
| `26-surprise-is-measured-in-bits` | `calibrate.py`, `compare.py`, `curve.py`, `guess.py`, `information.py`, `predictions.py` |
| `27-the-asteroid-that-vanished-behind-the-sun` | `center.py`, `fit.py`, `least_squares.py`, `means.py`, `sold.py` |
| `28-a-pocket-recommender` | `at_n.py`, `customer.py`, `evaluate.py`, `recommend.py`, `shop.py` |
| `29-factoring-taste` | `factorization.py`, `regularize.py`, `taste_map.py`, `train.py` |
| `30-slide-27` | `jazz_listener.py`, `slide27.py`, `three_versions.py` |


If a file appears in more than one chapter, each chapter folder keeps the version from that point in the book.

## Buy the book

- Preview: [https://www.pensarbem.com.br/ai-one-v1](https://www.pensarbem.com.br/ai-one-v1)
- Technology catalog: [https://www.pensarbem.com.br/tecnologia](https://www.pensarbem.com.br/tecnologia)
- Amazon: [https://www.amazon.com.br/dp/B0HHX87HW4](https://www.amazon.com.br/dp/B0HHX87HW4)

Full series: [series README](../README.md).

Source: Editora Pensar Bem · https://www.pensarbem.com.br
