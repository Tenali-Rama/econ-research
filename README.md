# CBAM and India: Trade Effects of the EU Carbon Border Adjustment Mechanism

Econometric research project studying how the EU's Carbon Border Adjustment Mechanism (CBAM) affects Indian exports, using a gravity-model / difference-in-differences approach.

## Repository structure

| Folder | Contents |
|---|---|
| `code/` | Python pipeline: data construction, gravity extraction, panel building, estimation, placebo tests, descriptives, and paper generation |
| `data/` | Raw and cleaned data (**raw data not included — see below**) |
| `output/` | Regression tables, figures, and run logs |
| `paper/` | Paper source (Markdown/LaTeX) and compiled PDF/DOCX |
| `meta/` | Project context, step-by-step plan, and checklist |
| `log/` | Research log |

## Data

The raw datasets are too large for GitHub (~1.6 GB) and are **not included** in this repository. Download them from the sources below, place them in `data/raw/`, and run the pipeline in `code/` (starting with `10_run_all.sh`) to rebuild the cleaned data.

| File | Size | Source |
|---|---|---|
| `BACI_HS12_V202601.zip` | 1.2 GB | [BACI International Trade Database (CEPII)](http://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37) — free download after registration |
| `Gravity_csv_V202211.zip` | 198 MB | [CEPII Gravity database](http://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=8) — free download after registration |
| `baci_hs12_india_exports.csv` | 127 MB | Extracted from BACI by `code/01_build_treatment.py` |

References: Gaulier & Zignago (2010), *BACI: International Trade Database at the Product-Level*, CEPII WP N°2010-23; Mayer & Zignago, *Notes on CEPII's distances measures (Gravity)*.

## Requirements

Python 3 with `pandas`, `pyarrow`, `statsmodels`, `matplotlib`, and `python-docx` (see `code/` for specifics).
