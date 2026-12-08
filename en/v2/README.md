# AI One — Volume 2 · Programming and Data

<p align="center">
  <a href="../../README.md"><img src="https://img.shields.io/badge/PT-Português-6b7280?style=for-the-badge" alt="Português"></a>
  &nbsp;
  <a href="../../en/README.md"><img src="https://img.shields.io/badge/EN-English-1D4ED8?style=for-the-badge" alt="English"></a>
</p>


<p align="center">
  <a href="https://www.pensarbem.com.br/ai-one-v2">
    <img src="../../docs/covers/ai-one-v2-en.png" alt="Cover of AI One Volume 2 · Programming and Data, Editora Pensar Bem" width="260">
  </a>
</p>


<p align="center">
  [![Preview and buy](https://img.shields.io/badge/Pensar_Bem-preview-009739?style=for-the-badge)](https://www.pensarbem.com.br/ai-one-v2)
  [![Amazon](https://img.shields.io/badge/Amazon-buy-FF9900?style=for-the-badge)](https://www.amazon.com.br/dp/B0H85JRK3T)
  [![Portuguese edition](https://img.shields.io/badge/Edição-português-009739?style=for-the-badge)](https://www.pensarbem.com.br/ai-one-v2)
</p>

Official companion source for **AI One: Volume 2 · Programming and Data**. Chapter examples, a Docker environment and the project the book builds. The e-book itself lives at [https://www.pensarbem.com.br/ai-one-v2](https://www.pensarbem.com.br/ai-one-v2).

Python from scratch to a data pipeline an auditor can run again, inside a New Mexico solar co-op that sent $47,000 of credit to the wrong people. Types, collections, functions, errors, files, classes and packages; NumPy for fourteen million inverter readings; pandas to clean member IDs with and without dashes, Wh that became kWh and a day that starts at 9 p.m.; honest charts, reproducibility, Git, tests and complexity — all of it for the membership meeting on Saturday, April 24.

## How to run

Open this folder in a terminal. With Docker installed and running:

```bash
docker build -t ai-one-v2-en .
docker run --rm -it -v "${PWD}:/projeto" ai-one-v2-en bash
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
| `00-before-you-begin` | `Dockerfile`, `hello.py`, `requirements.txt`, `versions.py` |
| `01-47-000-in-the-wrong-place` | `count.py`, `count_mb.py`, `count_v0.py` |
| `02-a-program-is-a-file-someone-can-run-again` | `factor.py`, `total.py`, `total_swapped.py`, `total_v0.py` |
| `03-a-christmas-holiday-in-amsterdam` | `min_version.py`, `zen.py`, `zen_cipher.py`, `zen_v0.py` |
| `04-text-that-looks-like-a-number` | `check_range.py`, `dollars.py`, `number_eu.py` |
| `05-lists-dictionaries-and-the-question-wheres-derek` | `lookup.py`, `register.py`, `statuses.py`, `zeros.py` |
| `06-deciding-and-repeating` | `commercial_share.py`, `half.py`, `if_v0.py`, `simple_trueup.py`, `sizes.py` |
| `07-functions-marlene-did-not-write` | `compare_sheets.py`, `duplicates.py`, `eu.py`, `factor_function.py`, `functions.py`, `functions_v0.py` |
| `08-when-it-goes-wrong-on-purpose` | `european_number_fn.py`, `usage_v0.py`, `validate.py`, `validate_year.py`, `validation.py` |
| `09-files-encodings-and-the-zoe-who-became-zoe` | `encoding.py`, `readings_c.py`, `tesuque_v0.py`, `which_encoding.py` |
| `10-objects-that-represent-things` | `models.py`, `plant.py`, `same_member.py`, `test_models.py` |
| `11-a-file-becomes-a-package` | `check_environment.py`, `functions.py`, `trueup/__init__.py`, `trueup/__main__.py`, `trueup/calculation.py`, `trueup/member_id.py`, `trueup/models.py`, `trueup/register.py` |
| `12-fourteen-million-readings` | `by_plant.py`, `compare.py`, `half_energy.py`, `year_readings.py` |
| `13-slice-filter-broadcast` | `best_factor.py`, `daily.py`, `estimate_gaps.py`, `gaps.py` |
| `14-vectors-and-matrices-now-fast` | `drawing.py`, `drawing_plants.py`, `inverters.py`, `similarity.py`, `without_february.py` |
| `15-a-table-with-names-on-the-columns` | `espanola_year.py`, `read_inverters.py`, `weather.py` |
| `16-selecting-without-vlookup` | `redo_spreadsheet.py`, `shares_by_plant.py`, `visible_sheet.py` |
| `17-the-member-id-with-and-without-dashes` | `cause1.py`, `clean_register.py`, `pairs.py`, `usage_types.py` |
| `18-wh-kwh-and-the-comma` | `cause2.py`, `photo.py`, `range.py`, `range_year.py`, `trueup/cleaning.py`, `trueup/reading.py` |
| `19-grouping-is-the-pivot-table-you-can-reread` | `credit_by_type.py`, `membership_table.py`, `trueup/generation.py`, `weak_days.py` |
| `20-joining-without-losing-anyone` | `as_it_should.py`, `check_join.py`, `crossing.py` |
| `21-the-day-that-starts-at-9-pm` | `cause3.py`, `hour_profile.py`, `timezone_c.py`, `trueup/timezone.py` |
| `22-charts-for-the-membership-meeting` | `bins.py`, `charts.py`, `pojoaque_year.py`, `titles_v0.py` |
| `23-the-notebook-that-gives-a-different-number-every-time` | `build_notebook.py`, `dirceu_credit.py`, `from_scratch.py`, `loss.py`, `read_notebook.py`, `run_cells.py`, `seeds.py`, `who_gets.py` |
| `24-where-did-this-number-come-from` | `check_columns.py`, `check_copy.py`, `check_copy2.py`, `check_raw.py`, `check_source.py`, `compare_copy.py`, `february_corrected.py`, `raw_manifest.py`, `trueup/dictionary.py`, `trueup/manifest.py`, `wesley_copy.py` |
| `25-git-for-whoever-saved-v7-this-time` | `.gitignore`, `trueup/__init__.py`, `trueup/calculation.py` |
| `26-tests-that-dr-claire-accepts` | `tests/test_calculation.py`, `tests/test_cleaning.py`, `tests/test_days.py`, `tests/test_february.py`, `tests/test_member_id.py`, `tests/test_register.py`, `tests/test_timezone.py`, `tests/test_zero_share.py` |
| `27-forty-minutes-to-match-two-lists` | `binary.py`, `grow.py`, `match.py`, `yearly_usage.py` |
| `28-memory-runs-out-too` | `chunks.py`, `march_text.py`, `march_types.py`, `parquet.py`, `trueup/readings.py`, `year_parquet.py` |
| `29-two-true-up-rules` | `by_type.py`, `experiment.py`, `limit.py`, `scenarios.py`, `trueup/record.py` |
| `30-the-pipeline-runs-by-itself` | `break_manifest.py`, `run.sh`, `trueup.toml`, `trueup/__init__.py`, `trueup/__main__.py`, `trueup/pipeline.py`, `trueup_test.toml` |
| `31-saturday-april-24` | `hq_in_the_year.py`, `README.md`, `tests/test_hq.py`, `tests/test_reconciliation.py`, `trueup/reconciliation.py`, `twenty_cents.py` |
| `a3-the-sunshare-generator` | `check_data.py`, `data/ged.py`, `data/generate_sunshare.py`, `data/inverters.py`, `data/register.py`, `data/sky.py`, `data/spreadsheet.py`, `data/world.py` |


If a file appears in more than one chapter, each chapter folder keeps the version from that point in the book.

## Buy the book

- Preview: [https://www.pensarbem.com.br/ai-one-v2](https://www.pensarbem.com.br/ai-one-v2)
- Technology catalog: [https://www.pensarbem.com.br/tecnologia](https://www.pensarbem.com.br/tecnologia)
- Amazon: [https://www.amazon.com.br/dp/B0H85JRK3T](https://www.amazon.com.br/dp/B0H85JRK3T)

Full series: [series README](../README.md).

Source: Editora Pensar Bem · https://www.pensarbem.com.br
