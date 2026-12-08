# AI One — Volume 5 · Computer Vision

<p align="center">
  <a href="../../README.md"><img src="https://img.shields.io/badge/PT-Português-6b7280?style=for-the-badge" alt="Português"></a>
  &nbsp;
  <a href="../../en/README.md"><img src="https://img.shields.io/badge/EN-English-1D4ED8?style=for-the-badge" alt="English"></a>
</p>


<p align="center">
  <a href="https://www.pensarbem.com.br/ai-one-v5">
    <img src="../../docs/covers/ai-one-v5-en.png" alt="Cover of AI One Volume 5 · Computer Vision, Editora Pensar Bem" width="260">
  </a>
</p>


<p align="center">
  [![Preview and buy](https://img.shields.io/badge/Pensar_Bem-preview-009739?style=for-the-badge)](https://www.pensarbem.com.br/ai-one-v5)
  [![Amazon](https://img.shields.io/badge/Amazon-buy-FF9900?style=for-the-badge)](https://www.amazon.com.br/dp/B0HJY2BFYZ)
  [![Portuguese edition](https://img.shields.io/badge/Edição-português-009739?style=for-the-badge)](https://www.pensarbem.com.br/ai-one-v5)
</p>

Official companion source for **AI One: Volume 5 · Computer Vision**. Chapter examples, a Docker environment and the project the book builds. The e-book itself lives at [https://www.pensarbem.com.br/ai-one-v5](https://www.pensarbem.com.br/ai-one-v5).

Computer vision with convolutional networks, inside a Kona coffee agtech whose app tells the grower whether a leaf has rust, Cercospora or leaf miner — and that used to confuse disease with shade, a rotated leaf with another plant and a blue table with rust. Convolution by hand, LeNet, AlexNet, VGG and ResNet, data augmentation, transfer learning, Grad-CAM, box detection, U-Net segmentation and severity measured as a percentage of the leaf, up to the day of the field validation.

## How to run

Open this folder in a terminal. With Docker installed and running:

```bash
docker build -t ai-one-v5-en .
docker run --rm -it -v "${PWD}:/projeto" ai-one-v5-en bash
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
| `00-before-you-begin` | `classes.py`, `data/download_mnist.py`, `data/download_weights.py`, `Dockerfile`, `hello.py`, `open_leaf.py`, `requirements.txt`, `versions.py` |
| `01-rust-or-sun` | `colors.py`, `crop.py`, `photo.py` |
| `02-an-image-is-a-matrix-someone-photographed` | `leaf/__init__.py`, `leaf/dataset.py`, `leak.py`, `mean.py`, `parts.py`, `size.py` |
| `03-the-mlp-that-counted-pixels` | `leaf/train.py`, `mlp.py`, `shift.py` |
| `04-a-three-by-three-filter` | `convolution.py`, `leaf/convolution.py`, `step_by_step.py` |
| `05-stride-padding-and-channels` | `channels.py`, `leaf/convolution.py`, `one_by_one.py`, `shapes.py` |
| `06-convolution-is-a-matrix-product` | `bands.py`, `leaf/convolution.py`, `race.py`, `small.py` |
| `07-the-filter-that-is-learned` | `filters.py`, `gradient.py`, `leaf/convolution.py`, `train_cnn.py` |
| `08-summarize-without-losing-what-matters` | `equivariance.py`, `field.py`, `leaf/networks.py`, `pooling.py`, `shift_cnn.py` |
| `09-a-network-from-1998` | `leaf/networks.py`, `lenet_leaves.py`, `lenet_mnist.py`, `mnist.py` |
| `10-september-2012` | `architectures.py`, `leaf/cost.py` |
| `11-three-by-three-blocks` | `depth.py`, `leaf/networks.py`, `three_by_three.py`, `vgg_time.py` |
| `12-many-paths-at-once` | `inception_cost.py`, `inception_leaves.py`, `leaf/networks.py` |
| `13-shortcuts-that-let-it-learn` | `gradient.py`, `leaf/networks.py`, `residual.py` |
| `14-normalize-channels` | `batch.py`, `by_channel.py`, `fuse.py`, `leaf/resnet.py`, `reestimate.py`, `train_bn.py` |
| `15-rotated-leaves` | `augment.py`, `colors.py`, `corners.py`, `crop.py`, `leaf/rotated.py`, `prediction.py`, `rotated.py`, `show.py` |
| `16-weights-borrowed-from-imagenet` | `compare.py`, `extract.py`, `few.py`, `first_layer.py`, `leaf/borrowed.py`, `map.py` |
| `17-unfreeze-with-care` | `leaf/tune.py`, `unfreeze.py` |
| `18-the-agronomist-disagrees-with-the-agronomist` | `agreement.py`, `ceiling.py`, `noise.py`, `suspects.py` |
| `19-the-network-learned-the-table` | `counterfactual.py`, `leaf/backgrounds.py`, `leaf/look.py`, `maps.py`, `train.py`, `where_looks.py` |
| `20-metrics-by-disease` | `confusion.py`, `decision.py` |
| `21-a-box-around-the-lesion` | `draw_boxes.py`, `iou.py`, `leaf/boxes.py`, `leaf/localization.py`, `locate.py` |
| `22-the-tip-and-the-petiole` | `leaf/points.py`, `points.py`, `straighten.py` |
| `23-many-boxes-one-answer` | `ap.py`, `leaf/detection.py`, `nms_leaf.py`, `windows.py` |
| `24-a-single-look` | `anchors.py`, `draw_yolo.py`, `eval_yolo.py`, `leaf/yolo.py`, `train_yolo.py`, `yolo_time.py` |
| `25-two-stages` | `compare.py`, `leaf/two_stage.py`, `proposals.py`, `times.py`, `tune_faster.py` |
| `26-raise-the-resolution` | `checkerboard.py`, `leaf/transpose.py`, `transpose.py` |
| `27-pixel-by-pixel` | `draw_masks.py`, `leaf/unet.py`, `segment.py` |
| `28-how-much-of-the-leaf-is-sick` | `count_lesions.py`, `severity.py` |
| `29-photos-from-the-real-world` | `leaf/quality.py`, `real_world.py` |
| `30-fit-in-a-pocket` | `compare_pocket.py`, `export.py`, `leaf/pocket.py`, `separable.py`, `time_onnx.py` |
| `31-the-similar-leaf` | `few_photos.py`, `halo.py`, `leaf/siamese.py`, `neighbors.py`, `train_siamese.py` |
| `32-before-the-agronomist-never-in-his-place` | `calibrate.py`, `leaf/decision.py`, `route.py` |
| `33-the-dataset-is-the-product` | `active.py`, `card.py` |
| `34-the-field-visit` | `field.py` |
| `35-september-15` | `day_15.py` |
| `36-what-the-network-sees` | `dreams.py`, `shuffle.py`, `style.py` |
| `a1-formats-and-formulas` | `check_formulas.py` |
| `a2-pocket-architectures` | `cards.py` |
| `a3-the-leaf-generator` | `check_leaves.py`, `data/camera.py`, `data/drawing.py`, `data/generate_dataset.py` |


If a file appears in more than one chapter, each chapter folder keeps the version from that point in the book.

## Buy the book

- Preview: [https://www.pensarbem.com.br/ai-one-v5](https://www.pensarbem.com.br/ai-one-v5)
- Technology catalog: [https://www.pensarbem.com.br/tecnologia](https://www.pensarbem.com.br/tecnologia)
- Amazon: [https://www.amazon.com.br/dp/B0HJY2BFYZ](https://www.amazon.com.br/dp/B0HJY2BFYZ)

Full series: [series README](../README.md).

Source: Editora Pensar Bem · https://www.pensarbem.com.br
