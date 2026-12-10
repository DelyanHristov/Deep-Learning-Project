"""Run the EventFlow pipeline notebooks in order.

The short path to the final result, as described in the README: the
preprocessing notebook first, then the final notebook. The other notebooks
are exploratory and do not have to run for the final result.

Usage:

    python scripts/run_all.py              # both notebooks
    python scripts/run_all.py --prepare    # only data_preparation.ipynb
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys

from fetch_data import find_dataset

PIPELINE = [
    "data_preparation.ipynb",
    "final_submission.ipynb",
]


def run(notebook: str) -> int:
    command = [
        "jupyter", "nbconvert",
        "--to", "notebook",
        "--execute",
        "--inplace",
        notebook,
    ]
    print(f"Running {notebook} ...", flush=True)
    return subprocess.call(command)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Run the pipeline notebooks in order."
    )
    parser.add_argument(
        "--prepare",
        action="store_true",
        help="run only data_preparation.ipynb",
    )
    args = parser.parse_args(argv)

    missing = [name for name, path in find_dataset().items() if path is None]
    if missing:
        print("Dataset files missing: " + ", ".join(missing))
        print("Run python scripts/fetch_data.py to see the search order.")
        return 1
    if shutil.which("jupyter") is None:
        print("jupyter is not on PATH, install requirements.txt first.")
        return 1

    notebooks = PIPELINE[:1] if args.prepare else PIPELINE
    for notebook in notebooks:
        if run(notebook) != 0:
            print(f"{notebook} failed, stopping here.")
            return 1
    print("Done, the results are in outputs/final_submission/.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
