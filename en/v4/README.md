# AI One — Volume 4 · Neural Networks

<p align="center">
  <a href="../../README.md"><img src="https://img.shields.io/badge/PT-Português-6b7280?style=for-the-badge" alt="Português"></a>
  &nbsp;
  <a href="../../en/README.md"><img src="https://img.shields.io/badge/EN-English-1D4ED8?style=for-the-badge" alt="English"></a>
</p>


<p align="center">
  <a href="https://www.pensarbem.com.br/ai-one-v4">
    <img src="../../docs/covers/ai-one-v4-en.png" alt="Cover of AI One Volume 4 · Neural Networks, Editora Pensar Bem" width="260">
  </a>
</p>


<p align="center">
  [![Preview and buy](https://img.shields.io/badge/Pensar_Bem-preview-009739?style=for-the-badge)](https://www.pensarbem.com.br/ai-one-v4)
  [![Amazon](https://img.shields.io/badge/Amazon-buy-FF9900?style=for-the-badge)](https://www.amazon.com.br/dp/B0HBLRTW8H)
  [![Portuguese edition](https://img.shields.io/badge/Edição-português-009739?style=for-the-badge)](https://www.pensarbem.com.br/ai-one-v4)
</p>

Official companion source for **AI One: Volume 4 · Neural Networks**. Chapter examples, a Docker environment and the project the book builds. The e-book itself lives at [https://www.pensarbem.com.br/ai-one-v4](https://www.pensarbem.com.br/ai-one-v4).

Neural networks from the first neuron, inside the admissions-exam scoring committee of a state university in Ohio that has to read seven hundred and thirty-eight thousand handwritten digits without repeating last year's disaster: 2.3% misread and thirty-seven lawsuits. Perceptron, XOR, activations, losses, computational graph, backpropagation by hand, an eighty-line derivative engine, an MLP in NumPy, optimizers, initialization, normalization, regularization and only then PyTorch — with calibration, rejection for human review and an audit trail that will stand up in court.

## How to run

Open this folder in a terminal. With Docker installed and running:

```bash
docker build -t ai-one-v4-en .
docker run --rm -it -v "${PWD}:/projeto" ai-one-v4-en bash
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
| `00-before-you-begin` | `data/download_mnist.py`, `Dockerfile`, `draw.py`, `hello.py`, `mnist.py`, `requirements.txt`, `versions.py` |
| `01-two-point-three-percent` | `averages.py`, `centroid.py`, `show_digit.py` |
| `02-an-idea-from-1943` | `neuron_1943.py` |
| `03-the-perceptron-decides` | `draw_weights.py`, `perceptron.py`, `three_and_eight.py` |
| `04-the-xor-that-stopped-the-research` | `xor_by_hand.py`, `xor_perceptron.py`, `xor_spaces.py` |
| `05-functions-that-fold-space` | `activations.py`, `three_linears.py`, `xor_relu.py` |
| `06-how-much-the-model-got-wrong` | `compare_losses.py`, `losses.py`, `softmax_naive.py`, `stable.py` |
| `07-a-calculation-becomes-a-graph` | `graph.py` |
| `08-backpropagation-by-hand` | `backprop_by_hand.py` |
| `09-a-derivative-engine-in-eighty-lines` | `engine/__init__.py`, `engine/net.py`, `engine/value.py`, `points.py`, `train_points.py` |
| `10-from-scalars-to-matrices` | `check_matrix.py`, `numpy_mlp/__init__.py`, `numpy_mlp/layers.py`, `timing.py` |
| `11-going-downhill-in-a-hurry` | `batch_size.py`, `mlp.py`, `numpy_mlp/data.py`, `numpy_mlp/optimizers.py`, `numpy_mlp/train.py` |
| `12-momentum-and-adam` | `compare_optimizers.py`, `numpy_mlp/optimizers.py`, `valley.py` |
| `13-the-right-step` | `large_step.py`, `rate_range.py`, `schedule.py`, `small_rate.py` |
| `14-starting-the-right-way` | `deep_signal.py`, `equal_weights.py`, `numpy_mlp/layers.py`, `ten_layers.py` |
| `15-normalizing-along-the-way` | `check_norm.py`, `forgot.py`, `numpy_mlp/layers.py`, `with_and_without.py` |
| `16-memorizing-is-not-learning` | `numpy_mlp/augment.py`, `numpy_mlp/layers.py`, `numpy_mlp/optimizers.py`, `numpy_mlp/train.py`, `regularize.py` |
| `17-tensors-and-the-same-engine-industrial` | `precision.py`, `same_graph.py`, `tensors.py` |
| `18-the-network-becomes-a-module` | `reader/__init__.py`, `reader/model.py`, `train_torch.py` |
| `19-data-that-arrives-in-batches` | `batches.py`, `reader/crop.py`, `reader/data.py`, `workers.py` |
| `20-the-training-loop-joanna-copied` | `copied.py`, `reader/model.py`, `reader/train.py`, `reproducible.py`, `resume.py` |
| `21-where-the-network-errs` | `gallery.py`, `reader/load.py`, `train_reader.py`, `where_it_errs.py` |
| `22-the-network-is-too-sure` | `calibration.py`, `reader/calibrate.py`, `reliability.py` |
| `23-when-not-to-read` | `cost.py`, `coverage.py`, `reader/decide.py` |
| `24-in-house-digits` | `again.py`, `fine_tune.py`, `reader/decide.py` |
| `25-three-digits-in-a-box` | `read_cards.py`, `reader/answer.py` |
| `26-the-network-against-the-tree` | `make_no_show.py`, `net_versus_tree.py` |
| `27-auditable` | `audit.py`, `challenge.py`, `reader/audit.py` |
| `28-reading-night` | `data/summer.py`, `night.py`, `reader/night.py`, `throughput.py` |
| `29-the-thirtieth-of-july` | `saturday.py`, `shuffle.py` |
| `a1-the-books-derivatives` | `check_derivatives.py` |
| `a2-pocket-pytorch` | `equivalents.py` |
| `a3-the-card-generator` | `check_cards.py`, `data/draw.py`, `data/form.py`, `data/make_forms.py`, `data/strokes.py` |


If a file appears in more than one chapter, each chapter folder keeps the version from that point in the book.

## Buy the book

- Preview: [https://www.pensarbem.com.br/ai-one-v4](https://www.pensarbem.com.br/ai-one-v4)
- Technology catalog: [https://www.pensarbem.com.br/tecnologia](https://www.pensarbem.com.br/tecnologia)
- Amazon: [https://www.amazon.com.br/dp/B0HBLRTW8H](https://www.amazon.com.br/dp/B0HBLRTW8H)

Full series: [series README](../README.md).

Source: Editora Pensar Bem · https://www.pensarbem.com.br
