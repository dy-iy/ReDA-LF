"""在目标域上用迁移生成的非弃权硬弱标签训练 TF-IDF + 逻辑回归（与 benchmark 保持完全同口径）。"""

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import sys
import warnings

sys.dont_write_bytecode = True

import joblib
import numpy as np
import sklearn
from sklearn.exceptions import ConvergenceWarning
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix
from sklearn.pipeline import Pipeline

if __package__:
    from .data import data_directory, dataset_input_hashes, load_data, read_csv, write_csv
    from .runner import classification_metrics
    from .task import CLASS_NAMES, CLASS_TITLES, TFIDF_CONFIG, TRANSFER_DIR, label_id, load_config
else:
    from data import data_directory, dataset_input_hashes, load_data, read_csv, write_csv
    from runner import classification_metrics
    from task import CLASS_NAMES, CLASS_TITLES, TFIDF_CONFIG, TRANSFER_DIR, label_id, load_config


LABELS = {"ham": 0, "spam": 1, "abstain": -1}
C_VALUES = (0.1, 1.0, 10.0)
SEED = 42


def load_training_data(version_dir, aggregator, splits, metadata):
    weak_path = version_dir / aggregator / "weak_labels.csv"
    upstream = json.loads((weak_path.parent / "metrics.json").read_text(encoding="utf-8"))
    if (
        upstream["lf_version"] != version_dir.name
        or upstream["aggregator"] != aggregator
        or upstream["data_split"]["csv_sha256"] != metadata["csv_sha256"]
    ):
        raise ValueError("上游迁移版本、聚合器或目标域数据划分不匹配")

    weak_train = [row for row in read_csv(weak_path) if row["split"] == "train"]
    by_id = {row["id"]: row for row in weak_train}
    if len(by_id) != len(weak_train) or set(by_id) != {row["id"] for row in splits["train"]}:
        raise ValueError("训练弱标签存在重复、缺失或多余 ID")

    train_rows, targets = [], []
    counts = Counter()
    for row in splits["train"]:
        weak = by_id[row["id"]]
        if weak["text"] != row["text"]:
            raise ValueError(f"训练弱标签正文不匹配：{row['id']}")
        label = LABELS[weak["weak_label"]]
        counts[weak["weak_label"]] += 1
        if label != -1:
            train_rows.append(row)
            targets.append(label)

    if len(train_rows) != upstream["train"]["n_labeled"]:
        raise ValueError("训练弱标签条数与上游指标不一致")
    return train_rows, np.asarray(targets, dtype=int), counts, upstream


def score_split(rows, predictions):
    gold = np.asarray([label_id(row["label"]) for row in rows], dtype=int)
    return {
        **classification_metrics(gold, predictions),
        "confusion_matrix": confusion_matrix(gold, predictions, labels=[0, 1]).tolist(),
    }


def train_logistic_for_aggregator(transfer_dir=TRANSFER_DIR, version_name="v1", aggregator="simple_vote"):
    transfer_dir = Path(transfer_dir).resolve()
    version_dir = transfer_dir / "versions" / version_name
    splits = load_data(transfer_dir)
    metadata = json.loads((data_directory() / "split.json").read_text(encoding="utf-8"))
    train_rows, targets, counts, upstream = load_training_data(version_dir, aggregator, splits, metadata)

    output_dir = version_dir / aggregator / "tfidf_lr_results"
    output_dir.mkdir(parents=True, exist_ok=True)

    # 极端跨域迁移下可能仅触发单一类别：记录结构化状态而不中断其余流程。
    if set(targets.tolist()) != {0, 1}:
        skipped = {
            "status": "skipped_single_class",
            "reason": "非弃权训练弱标签未同时覆盖 ham 和 spam，无法拟合二分类逻辑回归",
            "lf_version": version_name,
            "aggregator": aggregator,
            "model": "tfidf_logistic_regression",
            "train": {
                "total": len(splits["train"]),
                "used": len(train_rows),
                "abstained_removed": counts["abstain"],
                **{name: counts[name] for name in CLASS_NAMES},
            },
        }
        (output_dir / "metrics.json").write_text(
            json.dumps(skipped, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        (output_dir / "report.md").write_text(
            f"# {version_name} / {aggregator} / TF-IDF + LR\n\n"
            f"跳过训练：目标域非弃权弱标签仅含单类（ham={counts['ham']}，spam={counts['spam']}，弃权={counts['abstain']}）。\n",
            encoding="utf-8",
        )
        print(f"[{aggregator}] 跳过 TF-IDF+LR：训练弱标签仅覆盖单一类别（ham={counts['ham']}, spam={counts['spam']}）", flush=True)
        return skipped

    vectorizer = TfidfVectorizer(**TFIDF_CONFIG, max_features=100000, sublinear_tf=True)
    x_train = vectorizer.fit_transform([row["text"] for row in train_rows])
    x_valid = vectorizer.transform([row["text"] for row in splits["valid"]])

    tuning, best_model, best_score = [], None, -1.0
    for c_value in C_VALUES:
        model = LogisticRegression(C=c_value, solver="liblinear", max_iter=2000, random_state=SEED)
        with warnings.catch_warnings():
            warnings.simplefilter("error", ConvergenceWarning)
            model.fit(x_train, targets)
        valid_score = score_split(splits["valid"], model.predict(x_valid))
        tuning.append({
            "C": c_value,
            "spam_f1": valid_score["spam"]["f1"],
            "macro_f1": valid_score["macro_f1"],
            "accuracy": valid_score["accuracy"],
        })
        print(f"{version_name} {aggregator} C={c_value:g}: valid spam F1={valid_score['spam']['f1']:.4f}", flush=True)
        if valid_score["spam"]["f1"] > best_score:
            best_model, best_score = model, valid_score["spam"]["f1"]

    pipeline = Pipeline([("tfidf", vectorizer), ("logreg", best_model)])
    probabilities = {
        split: pipeline.predict_proba([row["text"] for row in splits[split]])
        for split in ("valid", "test")
    }
    inputs = [
        version_dir / aggregator / "weak_labels.csv",
        version_dir / aggregator / "metrics.json",
        version_dir / "lfs.py",
    ]
    result = {
        "status": "completed",
        "lf_version": version_name,
        "aggregator": aggregator,
        "model": "tfidf_logistic_regression",
        "train": {
            "total": len(splits["train"]),
            "used": len(train_rows),
            "abstained_removed": counts["abstain"],
            **{name: counts[name] for name in CLASS_NAMES},
        },
        "config": {
            "sklearn_version": sklearn.__version__,
            "vectorizer": {
                **TFIDF_CONFIG,
                "max_features": 100000,
                "sublinear_tf": True,
                "vocabulary_size": len(vectorizer.vocabulary_),
            },
            "logistic_regression": {
                "C": best_model.C,
                "solver": "liblinear",
                "max_iter": 2000,
                "random_state": SEED,
                "class_weight": None,
            },
            "training_target": "non-abstained train hard weak_label",
            "selection": "valid spam F1; ties use first C",
            "prediction": "argmax; no abstention",
            "class_order": list(CLASS_NAMES),
            "upstream_label_model": upstream["label_model"],
        },
        "tuning": tuning,
        **{split: score_split(splits[split], probs.argmax(axis=1)) for split, probs in probabilities.items()},
        "input_sha256": {
            **{p.relative_to(transfer_dir).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs},
            **dataset_input_hashes(data_directory(), (f"{s}.csv" for s in splits)),
        },
    }

    joblib.dump(pipeline, output_dir / "model.joblib", compress=3)
    for split, probs in probabilities.items():
        predicted = probs.argmax(axis=1)
        rows = [
            {
                "id": row["id"],
                "gold": row["label"],
                "prediction": CLASS_NAMES[int(predicted[i])],
                "p_ham": float(probs[i, 0]),
                "p_spam": float(probs[i, 1]),
            }
            for i, row in enumerate(splits[split])
        ]
        write_csv(output_dir / f"{split}_predictions.csv", rows, ["id", "gold", "prediction", "p_ham", "p_spam"])

    (output_dir / "metrics.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8"
    )
    lines = [
        f"# {version_name} / {aggregator} / TF-IDF + LR",
        "",
        f"训练 {len(train_rows)}/{len(splits['train'])} 条；ham {counts['ham']}，spam {counts['spam']}；移除弃权 {counts['abstain']} 条。",
        "",
        f"词 1–2 gram；验证集 spam F1 选 C={best_model.C:g}；seed={SEED}；完整预测、不弃权。",
        "",
        "| 集合 | 条数 | Accuracy | Macro-F1 | " + " | ".join(f"{t} F1" for t in CLASS_TITLES) + " |",
        "| --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for split in ("valid", "test"):
        m = result[split]
        lines.append(
            f"| {split} | {m['n_samples']} | {m['accuracy']:.2%} | {m['macro_f1']:.2%} | "
            f"{m['ham']['f1']:.2%} | {m['spam']['f1']:.2%} |"
        )
    (output_dir / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(
        f"{aggregator}: test accuracy={result['test']['accuracy']:.4f}, "
        f"macro F1={result['test']['macro_f1']:.4f}, spam F1={result['test']['spam']['f1']:.4f}; {output_dir}",
        flush=True,
    )
    return result


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    config = load_config()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default=config.get("transfer_version", "v1"))
    parser.add_argument("--aggregator", nargs="+", choices=("Snorkel", "simple_vote"), default=["Snorkel", "simple_vote"])
    args = parser.parse_args()
    for agg in args.aggregator:
        train_logistic_for_aggregator(TRANSFER_DIR, args.version, agg)


if __name__ == "__main__":
    main()
