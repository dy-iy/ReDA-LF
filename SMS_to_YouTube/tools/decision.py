"""版本状态判断（保持与 benchmark/tools/train_bert.py 接口一致）。"""

from pathlib import Path


def was_rejected(version_dir):
    return (Path(version_dir) / "rejected.json").is_file()
