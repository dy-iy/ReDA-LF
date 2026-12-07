"""Resolve the shared data directory and record input file hashes."""

import hashlib
import os
from pathlib import Path


DEFAULT_DATA_ROOT = Path(__file__).resolve().parents[2] / "data"


def dataset_path(dataset):
    """Find a task's data independently of the experiment directory."""
    root = os.environ.get("RESCO_DATA_ROOT")
    data_root = Path(root).expanduser().resolve() if root else DEFAULT_DATA_ROOT
    return data_root / dataset


def dataset_input_hashes(data_dir, csv_filenames):
    """Keep input identifiers stable across data moves and custom roots."""
    return {
        f"data/{name}": hashlib.sha256((data_dir / name).read_bytes()).hexdigest()
        for name in ("split.json", *csv_filenames)
    }
