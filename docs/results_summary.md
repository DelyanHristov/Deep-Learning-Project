# Results summary

A short version of `outputs/final_submission/final_results.csv`, for the
presentation. The full table with the validation column and the confidence
intervals is in the README.

## Test log loss (lower is better)

| Model | Test log loss |
|---|---|
| uniform | 2.639 |
| previous-event table | 1.807 |
| template logistic regression | 1.752 |
| LightGBM, 195 engineered features | 1.482 |
| GRU | 1.462 |
| hybrid GRU with windowed attention | 1.453 |
| causal Transformer, 16-event window | 1.450 |
| TCN | 1.427 |
| pool of the four deep models | 1.433 |

## How to read it

- The engineered LightGBM features remove about 1.16 log loss against the
  uniform baseline. The sequence models add about 0.05 more on top of that.
- The TCN alone scores slightly better on the test set than the pool, but the
  pool won on validation (1.409 against 1.431), and the rule was to choose on
  validation and read the test set once, at the end.
- The test intervals of the four deep models overlap, so the honest statement
  is that they are tied within noise, not that one of them is the best.
- Every number above is produced by `final_submission.ipynb` and can be
  reproduced with `python scripts/run_all.py`.
