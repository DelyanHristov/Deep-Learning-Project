# Evaluation protocol

Working notes, so every notebook uses the same numbers. `data_preparation.ipynb`
implements this, and everything below reads its output from `prepared_data/`.

## Split

- The 6,500 training systems are split **by system**, seed `2210`:
  - **fit**: 5,200 systems, used for training;
  - **validation**: 1,300 systems, used for every choice.
- Validation targets are the next events at positions 90-220, the same range
  where the test cutoffs fall: 120,500 targets.
- No preprocessing statistic may be fitted outside the fit split.

## Scoring

- Metric: multiclass log loss, lower is better (uniform = 2.639 on test).
- Standard errors are clustered by system, and models are compared on paired
  differences over the same targets.
- The final models are reported on the 900 test prefixes with 95% bootstrap
  intervals. Test labels are loaded only in section 7 of
  `final_submission.ipynb`, after every model is fixed.

## Bookkeeping

- Every trained model gets a row in `outputs/experiment_log.csv`, assembled by
  `experiment_log.ipynb`, run last.
- Hyperparameter searches: LightGBM in `lightgbm_tuning.ipynb` (30 Optuna
  trials), deep models in `deep_model_search.ipynb`.
