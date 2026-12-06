"""Resolve this dev200 experiment's local frozen data directory and record input hashes."""

import hashlib
import os
from pathlib import Path


DEFAULT_DATA_ROOT = Path(__file__).resolve().parents[1] / "data"


def dataset_path(dataset):
    """Always use this dev200 directory's local data/ unless RESCO_DEV_DATA_ROOT overrides it."""
    root = os.environ.get("RESCO_DEV_DATA_ROOT")
    data_root = Path(root).expanduser().resolve() if root else DEFAULT_DATA_ROOT
    return data_root / dataset


def dataset_input_hashes(data_dir, csv_filenames):
    """Keep input identifiers stable across data moves and custom roots."""
    return {
        f"data/{name}": hashlib.sha256((data_dir / name).read_bytes()).hexdigest()
        for name in ("split.json", *csv_filenames)
    }
