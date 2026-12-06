"""加载并离线校验目标域共享固定划分（data/<target_dataset>/）。"""

import csv
import hashlib
import json
import os
from pathlib import Path

if __package__:
    from .task import CLASS_NAMES, DATASET, TRANSFER_DIR
else:
    from task import CLASS_NAMES, DATASET, TRANSFER_DIR


REPO_ROOT = TRANSFER_DIR.parent
DEFAULT_DATA_ROOT = REPO_ROOT / "data"


def data_directory(dataset=None):
    target = dataset or DATASET
    root = os.environ.get("RESCO_DATA_ROOT")
    data_root = Path(root).expanduser().resolve() if root else DEFAULT_DATA_ROOT
    return data_root / target


def dataset_input_hashes(data_dir, csv_filenames):
    data_dir = Path(data_dir)
    return {
        f"data/{name}": hashlib.sha256((data_dir / name).read_bytes()).hexdigest()
        for name in ("split.json", *csv_filenames)
    }


def read_csv(path, expected=None):
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if expected is not None and reader.fieldnames != expected:
            raise ValueError(f"{Path(path).name} 字段必须是 {expected}")
        rows = list(reader)
    if any(None in row or any(value is None for value in row.values()) for row in rows):
        raise ValueError(f"{Path(path).name} 存在列数不一致的记录")
    return rows


def write_csv(path, rows, columns):
    with Path(path).open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def load_data(folder=None):
    """返回目标域 train / valid / test，校验 SHA-256 与字段契约；训练集不含金标。"""
    del folder
    data_dir = data_directory()
    metadata_path = data_dir / "split.json"
    if not metadata_path.is_file():
        raise FileNotFoundError(f"找不到目标域数据划分文件：{metadata_path}")
    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    counts = metadata["counts"]
    expected_hashes = metadata.get("csv_sha256", {})

    splits, all_ids = {}, set()
    for split in ("train", "valid", "test"):
        path = data_dir / f"{split}.csv"
        if not path.is_file():
            raise FileNotFoundError(f"找不到目标域数据文件：{path}")
        if split in expected_hashes:
            actual_hash = hashlib.sha256(path.read_bytes()).hexdigest()
            if actual_hash != expected_hashes[split]:
                raise ValueError(f"{path} 校验失败：SHA-256 与 split.json 不一致")
        expected_cols = ["id", "text"] if split == "train" else ["id", "text", "label"]
        rows = read_csv(path, expected=expected_cols)
        if len(rows) != counts[split]:
            raise ValueError(f"{path.name} 条数不匹配：期望 {counts[split]}，实际 {len(rows)}")
        ids = {row["id"] for row in rows}
        if len(ids) != len(rows) or ids & all_ids:
            raise ValueError(f"{path.name} 存在重复或跨划分冲突的样本 ID")
        if split != "train":
            if any(row["label"] not in CLASS_NAMES for row in rows):
                raise ValueError(f"{path.name} 存在无效标签")
        all_ids.update(ids)
        splits[split] = rows
    return splits
