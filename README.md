# EventFlow: next-event prediction

AI2210 Deep Learning group project. For each system's event history, the model gives a probability for each of the 14 possible next events. The score is multiclass log loss, lower is better. A generative study samples multi-step continuations from held-out prefixes and compares them with the real ones.

## Results

| Model | Validation log loss | Test log loss (95% CI) |
|---|---|---|
| uniform | | 2.639 |
| previous-event table | | 1.807 (1.731–1.885) |
| template logistic regression | | 1.752 (1.676–1.833) |
| LightGBM, 195 engineered features | 1.461 | 1.482 (1.396–1.570) |
| GRU | 1.425 | 1.462 (1.377–1.547) |
| hybrid GRU with windowed attention | 1.418 | 1.453 (1.363–1.545) |
| causal Transformer, 16-event window | 1.423 | 1.450 (1.362–1.539) |
| TCN | 1.431 | 1.427 (1.338–1.518) |
| **final model: pool of the four deep models** | **1.409** | **1.433 (1.347–1.520)** |

- **Validation** is 1,300 training systems held out from training, scored at the event positions 90–220 where the test cutoffs fall. It made every choice.
- **Test** is the 900 provided test prefixes, with 95% bootstrap intervals. It gives the results of the final models.
- The numbers come from `outputs/final_submission/final_results.csv`.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

- Python 3.12, tested on macOS with an Apple M4 Max. The neural networks use the Apple GPU (MPS) when it is available, and the CPU otherwise.
- Put `eventflow_train.csv`, `eventflow_test.csv` and `eventflow_test_labels.csv` in `AI2210_EventFlow_Dataset/`. The notebooks also look in the current folder and in `data/`, or you can set `DATA_DIR` in the setup cells of `data_preparation.ipynb` and `data_analysis.ipynb`.

## Reproducing the final result

```bash
jupyter nbconvert --to notebook --execute --inplace data_preparation.ipynb
jupyter nbconvert --to notebook --execute --inplace final_submission.ipynb
```

The first notebook does the preprocessing and the feature engineering, and saves the results in `prepared_data/`. It takes under a minute, and the folder needs about 2.5 GB. If the folder is missing, the model notebooks run `data_preparation.ipynb` themselves.

Every hyperparameter chosen in `lightgbm_tuning.ipynb` and `deep_model_search.ipynb` is written in the code of `final_submission.ipynb`. It writes to `outputs/final_submission/`:
- `test_predictions.csv`: the final probabilities for the 900 test prefixes;
- `final_results.csv`, `validation_results.csv`, `controlled_experiments.csv` and `generation_diagnostics.csv`;
- `figures/` and `models/`.

The test labels are read only in its section 7, after every model is fixed. A full run took 100 minutes on an Apple M4 Max. Results can differ in the last digits between devices, because GPU and multi-threaded sums are not bit-identical.

## Notebooks

Run them from the repository root, in this order. `experiment_log.ipynb` reads the results of the others.

| Notebook | What it does |
|---|---|
| `data_analysis.ipynb` | the data findings behind each choice in the final pipeline: positions, transitions, history length, timing and sensors |
| `data_preparation.ipynb` | validation split, sensor cleaning, per-event table, the 195 features and the sequence tensors, saved in `prepared_data/` |
| `shared_code.ipynb` | the scoring functions, LightGBM training, the four deep models and their training loop; the model notebooks load it with `%run` |
| `lightgbm_tuning.ipynb` | Optuna search for LightGBM, 30 trials |
| `deep_model_search.ipynb` | weight decay and width search for the four deep models |
| `final_submission.ipynb` | **the final pipeline**: LightGBM, four deep sequence models, their pool, model comparison, two controlled experiments, error analysis, generative study, test evaluation |
| `controlled_experiments.ipynb` | controlled experiments: attention window, long-range inputs, sensors, time gaps and each LightGBM feature group |
| `experiment_log.ipynb` | gathers the results of the other notebooks into `outputs/experiment_log.csv`; run it last |

`template.ipynb` is the course's baseline template and is not part of the pipeline.


## Repository layout

- `outputs/<notebook name>/` -- every figure, table and saved model, as written by the notebooks;
- `scripts/fetch_data.py` -- checks that the three dataset CSVs are in place before a run (`python scripts/fetch_data.py`, or `--dir PATH` to search a folder first);
- `scripts/run_all.py` -- runs `data_preparation.ipynb` and then `final_submission.ipynb`, the short path to the final result (`python scripts/run_all.py`);
- `docs/` -- the dataset schema, the evaluation protocol and a short results summary.
- `CHANGELOG.md` -- what changed on each day of the project.
## Experiment log

`outputs/experiment_log.csv` has one row per trained model or experiment: the model comparison, the controlled experiments, the 30 Optuna trials, the deep model search and the final test evaluation. Each notebook's own tables and figures are in `outputs/<notebook name>/`.

## Validation protocol

- The 6,500 training systems are split by system with seed 2210:
  - **fit**, 5,200 systems, for training;
  - **validation**, 1,300 systems, for every choice: hyperparameters, early stopping, calibration, pool weights and model selection.
- Validation targets are the next events at positions 90–220, like the test cutoffs: 120,500 targets.
- The final models are scored on the 900 test prefixes. The controlled experiments and the error analysis use the validation set.
- Standard errors are clustered by system, and models are compared by paired differences on the same targets.
- Every preprocessing statistic is fitted on the fit split, and every feature uses only events up to the current one.
