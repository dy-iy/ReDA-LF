"""目标域任务契约：读取 config.json 中的目标数据集与统一标签定义。"""

import json
from pathlib import Path

TRANSFER_DIR = Path(__file__).resolve().parents[1]
CONFIG_PATH = TRANSFER_DIR / "config.json"


def load_config():
    return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))


CONFIG = load_config()
DATASET = CONFIG["target_dataset"]
CLASS_TITLES = ("ham", "spam")
CLASS_NAMES = CLASS_TITLES
CARDINALITY = len(CLASS_NAMES)
LABEL_IDS = {name: i for i, name in enumerate(CLASS_NAMES)}
LABELS = {-1: "abstain", **dict(enumerate(CLASS_NAMES))}
VALID_VOTES = (-1, *range(CARDINALITY))
TFIDF_CONFIG = {"analyzer": "word", "ngram_range": (1, 2)}


def label_id(value):
    """接受整数类别编号或标准标签名，拒绝未知标签。"""
    if type(value) is int and 0 <= value < CARDINALITY:
        return value
    if value not in LABEL_IDS:
        raise ValueError(f"{DATASET} 无效标签：{value!r}")
    return LABEL_IDS[value]
