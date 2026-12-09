# Dataset schema

Notes on the three CSV files of the AI2210 EventFlow dataset. The files are
not stored in this repository; they are expected in `AI2210_EventFlow_Dataset/`,
in `data/`, in the repository root, or in the folder given by `DATA_DIR`.
`scripts/fetch_data.py` checks a local copy without loading the data.

## Files

| File | Contents |
|---|---|
| `eventflow_train.csv` | Full event histories of the 6,500 training systems. |
| `eventflow_test.csv` | 900 test prefixes: event histories cut at a per-system cutoff. |
| `eventflow_test_labels.csv` | The true next event for each test prefix, the labels we score against. |

## Event model

- Every system produces a sequence of discrete events; the task is to predict
  the next event from the history so far.
- There are 14 possible event types, so a uniform prediction scores
  log loss 2.639 on the test set.
- Each event row carries the event type, the time since the previous event,
  and the sensor readings observed around it. The sensor spikes, the run
  lengths and the time gaps are analysed in `data_analysis.ipynb`.
- Histories are long enough for test cutoffs to fall in the 90-220 position
  range, which is why validation targets are taken at the same positions.

## Splits

- Training systems are split by system with seed 2210: 5,200 fit, 1,300 validation.
- The 900 test prefixes are the official course split and are scored once,
  after every model choice is fixed.
