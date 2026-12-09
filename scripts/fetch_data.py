"""Locate the EventFlow dataset files used by the AI2210 project.

The three dataset CSVs are not part of the repository, so the notebooks
look for them in a few standard places. This script reports which copies
it finds and whether they look complete, without loading the data.

Usage:

    python scripts/fetch_data.py              # search the default folders
    python scripts/fetch_data.py --dir PATH   # search PATH before them
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

FILES = [
    "eventflow_train.csv",
    "eventflow_test.csv",
    "eventflow_test_labels.csv",
]


def candidate_dirs(extra: Path | None = None) -> list[Path]:
    """Search order mirrors the setup cells of the notebooks."""
    env_dir = os.environ.get("DATA_DIR")
    dirs = [Path("AI2210_EventFlow_Dataset"), Path("data"), Path(".")]
    if env_dir:
        dirs.insert(0, Path(env_dir))
    if extra is not None:
        dirs.insert(0, extra)
    return dirs


def find_dataset(extra: Path | None = None) -> dict[str, Path | None]:
    found: dict[str, Path | None] = {name: None for name in FILES}
    for directory in candidate_dirs(extra):
        for name in FILES:
            if found[name] is None:
                path = directory / name
                if path.is_file():
                    found[name] = path
    return found


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check that the EventFlow dataset files are in place."
    )
    parser.add_argument(
        "--dir",
        type=Path,
        default=None,
        help="folder to search before the default ones",
    )
    args = parser.parse_args(argv)
    found = find_dataset(args.dir)
    for name, path in found.items():
        if path is None:
            print(f"MISSING  {name}")
        else:
            size_mb = path.stat().st_size / 1e6
            print(f"OK       {name}  ({path}, {size_mb:.1f} MB)")
    missing = [name for name, path in found.items() if path is None]
    if missing:
        print(
            "\nPut the three CSVs in AI2210_EventFlow_Dataset/, data/ or the "
            "repository root, or point DATA_DIR at the folder that has them."
        )
        return 1
    print("\nDataset complete, the notebooks can run.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
