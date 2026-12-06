# House Prices: Advanced Regression Techniques

A completed Kaggle regression project progressing from a baseline to feature engineering and complementary ensembles. The goal is to predict sale prices of homes in Ames, Iowa from property characteristics.

**Final result: 0.11723 leaderboard score; observed rank 347 / 4,615 teams (top 7.5%).** The project concluded on December 6, 2026 with E3 as its best verified submission. The initial top-1% aspiration was not reached.

## Results

| Experiment | Five-fold log RMSE ↓ | Kaggle score ↓ | Observed rank | Approach |
|---|---:|---:|---:|---|
| E1 | 0.13283 | 0.13217 | 2,533 / 4,634 | Gradient boosting baseline |
| E2 | 0.12518 | 0.11791 | 383 / 4,635 | Feature engineering and four-model blend |
| **E3 — final** | **0.12053** | **0.11723** | **347 / 4,615** | E2 + SVR + CatBoost |

E3 reduced validation log RMSE by **3.71%** against an E2 control reproduced exactly in the same Kaggle run. It improved on four of five folds. Its leaderboard score improved by 0.00068 over E2.

Ranks and team counts are point-in-time observations from the respective submissions. They change over time. These are recorded results, not a claim about current rank.

## Final model

An equal-weight blend in natural-log price space combines:

1. **E2 ensemble:** equal parts RidgeCV, ElasticNet, XGBoost and LightGBM.
2. **SVR ensemble:** mean predictions from three RBF support-vector regressors.
3. **CatBoost:** depth-4 trees with native categorical handling.

The blended prediction is exponentiated back to dollars. E2 feature preparation includes training-fold neighborhood frontage imputation, area/bathroom/age/amenity features, explicit quality ordering, one-hot encoding, and log transforms plus robust scaling for linear and kernel models.

E3 also compares polynomial kernel ridge, training-fold quantile clipping for ElasticNet, deeper CatBoost, and smoother XGBoost. These alternatives and the fixed blend definitions are visible in the notebook. Individual SVR and CatBoost models did not beat E2 alone; their different error patterns helped the final blend.

## Validation

- Identical five shuffled folds, `random_state=42`, across E1–E3.
- All 1,460 labeled homes retained, including unusual homes.
- RMSE measured on `np.log(SalePrice)`, matching the competition's log-price objective.
- Learned preprocessing fitted inside each training fold.
- No external predictions, test labels, or hand-adjusted extreme predictions.
- Fold assignment SHA256: `839303b5ca3272eec75083c18c8a11a44db95f64a797d8e17b52a47e4c0dbcec`.

These folds were reused for model selection, so the winning validation score is a development estimate rather than an unbiased final test. Much of E3's improvement came from the difficult third fold. Performance on this educational dataset should not be treated as evidence for a production appraisal system or another housing market.

## Repository contents

- [`notebooks/house_prices_e1.ipynb`](notebooks/house_prices_e1.ipynb): baseline and first submission workflow.
- [`notebooks/house_prices_e2.ipynb`](notebooks/house_prices_e2.ipynb): feature engineering and linear/boosting comparisons.
- [`notebooks/house_prices_e3.ipynb`](notebooks/house_prices_e3.ipynb): final kernel/CatBoost experiments and blend.
- [`results/experiment_history.csv`](results/experiment_history.csv): compact experiment results.
- [`results/final_kaggle_run.json`](results/final_kaggle_run.json): final validation result and model versions.
- [`results/final_kaggle_submission.json`](results/final_kaggle_submission.json): successful submission score and observed rank.
- [`scripts/run_notebook.py`](scripts/run_notebook.py): local notebook execution helper.

Notebook outputs are cleared for a compact source repository. Raw competition data, predictions, credentials, local paths and generated artifacts are excluded.

## Run on Kaggle

1. Create a notebook for [House Prices — Advanced Regression Techniques](https://www.kaggle.com/competitions/house-prices-advanced-regression-techniques).
2. Import `notebooks/house_prices_e3.ipynb` and attach the competition input.
3. Use a CPU session and run all cells. No GPU is required.
4. Inspect `validation_results.csv` and the generated `submission.csv` in notebook output.

The notebook writes predictions but does not automatically submit them.

## Run locally

Use Python 3.13. Download the authorized competition files from Kaggle into `data/`: `train.csv`, `test.csv`, `sample_submission.csv`, and `data_description.txt`. Accept any applicable competition terms through Kaggle yourself before obtaining the data.

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/run_notebook.py e3
```

Outputs are written under `outputs/e3/`, and the executed notebook under `outputs/`. `e1` and `e2` are also supported. On macOS, XGBoost/LightGBM may require an installed OpenMP runtime.

The recorded Kaggle model versions are scikit-learn 1.6.1, XGBoost 3.4.1, LightGBM 4.6.0 and CatBoost 1.2.10. Supporting package versions and platform differences can change results slightly. The original local E3 score was 0.1205893; the final Kaggle score was 0.1205341. Reported final results refer to the saved Kaggle run.

## Provenance and references

Final Kaggle notebook: [House Prices — E3 Kernel and CatBoost Ensemble, version 378841536](https://www.kaggle.com/code/sijanregmi/house-prices-e3-kernel-and-catboost-ensemble?scriptVersionId=378841536). The original notebook is private; this repository provides the public source.

Public workflows that informed the feature preparation and ensembling ideas:

- [Serigne — Stacked Regressions](https://www.kaggle.com/code/serigne/stacked-regressions-top-4-on-leaderboard)
- [Nanashi — House Prices Solution](https://www.kaggle.com/code/jesucristo/1-house-prices-solution-top-1)
- [Data Doctors — House Prices workflow](https://github.com/data-doctors/kaggle-house-prices-advanced-regression-techniques)

Dataset credit: Dean De Cock's Ames Housing dataset, distributed for this competition by Kaggle. Download data from the original source; this repository does not redistribute it.
