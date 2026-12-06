"""跨领域标注脚本迁移评估：将源域 LF 脚本直接运行在目标域，输出 Snorkel 与 simple_vote 指标及逐条 LF 迁移诊断。"""

import argparse
import csv
import hashlib
from importlib.metadata import PackageNotFoundError, version as pkg_version
import json
from pathlib import Path
import shutil
import sys
from types import ModuleType

sys.dont_write_bytecode = True

import numpy as np
from snorkel.labeling.model import LabelModel

if __package__:
    from .data import data_directory, load_data, read_csv
    from .task import CLASS_NAMES, CLASS_TITLES, LABELS, TRANSFER_DIR, label_id, load_config
else:
    from data import data_directory, load_data, read_csv
    from task import CLASS_NAMES, CLASS_TITLES, LABELS, TRANSFER_DIR, label_id, load_config


AGGREGATORS = ("Snorkel", "simple_vote")


class LFValidationError(ValueError):
    """标注函数文件、接口或投票不符合二分类约定。"""


def percent(value):
    return "—" if value is None else f"{value:.2%}"


def sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def sync_source_lfs(transfer_dir=TRANSFER_DIR, source_lfs=None, force=False):
    """确保 versions/<transfer_version>/lfs.py 存在；指定 force 或缺失时从源域同步。"""
    transfer_dir = Path(transfer_dir).resolve()
    config = load_config()
    version_name = config.get("transfer_version", "v1")
    src_path = Path(source_lfs).resolve() if source_lfs else (transfer_dir / config["source_lfs"]).resolve()
    dst_path = transfer_dir / "versions" / version_name / "lfs.py"
    dst_path.parent.mkdir(parents=True, exist_ok=True)

    if force or not dst_path.is_file():
        if not src_path.is_file():
            raise FileNotFoundError(f"找不到源域标注脚本：{src_path}")
        shutil.copy2(src_path, dst_path)

    return {
        "transfer_version": version_name,
        "source_path": str(src_path),
        "source_exists": src_path.is_file(),
        "source_sha256": sha256_file(src_path) if src_path.is_file() else None,
        "target_lfs_path": str(dst_path),
        "target_lfs_sha256": sha256_file(dst_path),
        "matches_source": src_path.is_file() and sha256_file(src_path) == sha256_file(dst_path),
    }


def load_lfs(path):
    """隔离加载指定 lfs.py，校验 LFS 列表与函数唯一性。"""
    path = Path(path)
    source = path.read_text(encoding="utf-8-sig")
    module = ModuleType("transferred_lfs")
    module.__file__ = str(path)
    try:
        exec(compile(source, str(path), "exec"), module.__dict__)
    except Exception as error:
        raise LFValidationError(f"lfs.py 无法加载（{type(error).__name__}: {error}）") from None
    lfs = getattr(module, "LFS", None)
    if not isinstance(lfs, (list, tuple)) or len(lfs) < 3:
        raise LFValidationError("lfs.py 的 LFS 列表至少需要 3 个普通 LF 函数")
    if any(not callable(lf) or not hasattr(lf, "__name__") for lf in lfs):
        raise LFValidationError("LFS 中每一项都必须是命名函数")
    names = [lf.__name__ for lf in lfs]
    if len(names) != len(set(names)):
        raise LFValidationError("LFS 中的 LF 名称必须唯一")
    return lfs


def apply_lfs(rows, lfs):
    """对数据集逐样本执行所有 LF，返回二维投票矩阵 L（取值 -1/0/1）。"""
    votes = np.empty((len(rows), len(lfs)), dtype=int)
    for i, row in enumerate(rows):
        for j, lf in enumerate(lfs):
            try:
                vote = lf(row["text"])
            except Exception as error:
                raise LFValidationError(
                    f"LF {lf.__name__} 在样本 {row['id']} 上运行失败（{type(error).__name__}）"
                ) from None
            if isinstance(vote, (bool, np.bool_)) or not isinstance(vote, (int, np.integer)) or vote not in (-1, 0, 1):
                raise LFValidationError(f"LF {lf.__name__} 返回了非法标签 {vote!r}；仅允许 -1/0/1")
            votes[i, j] = int(vote)
    return votes


def simple_vote(L):
    """无权重多数投票：忽略弃权，平票或全弃权时返回 -1。"""
    L = np.asarray(L, dtype=int)
    counts = np.column_stack([(L == label).sum(axis=1) for label in (0, 1)])
    totals = counts.sum(axis=1, keepdims=True)
    probabilities = np.full(counts.shape, 0.5, dtype=float)
    np.divide(counts, totals, out=probabilities, where=totals != 0)
    predictions = counts.argmax(axis=1)
    predictions[counts[:, 0] == counts[:, 1]] = -1
    return predictions, probabilities


def estimate_class_balance(valid_labels):
    """仅使用目标域验证集标签估计类别先验。"""
    labels = np.asarray(valid_labels, dtype=int)
    counts = np.bincount(labels, minlength=2)
    if (counts == 0).any():
        raise ValueError("目标域验证集必须同时包含 ham 和 spam 才能估计类别先验")
    return (counts / counts.sum()).tolist()


def predict_snorkel(model, L):
    L = np.asarray(L, dtype=int)
    labels, probabilities = model.predict(L, return_probs=True, tie_break_policy="abstain")
    if not np.isfinite(probabilities).all():
        raise RuntimeError("Snorkel 返回了无效概率，请检查迁移投票矩阵")
    labels[(L == -1).all(axis=1)] = -1
    return labels.astype(int), probabilities


def snorkel_aggregate(L_train, class_balance):
    """在目标域训练集投票矩阵上拟合 Snorkel LabelModel。"""
    L_train = np.asarray(L_train, dtype=int)
    if (L_train == -1).all():
        raise ValueError("迁移脚本在目标域训练集上全部弃权，无法拟合 Snorkel LabelModel")
    model = LabelModel(cardinality=2, verbose=False, device="cpu")
    model.fit(
        L_train=L_train,
        class_balance=list(class_balance),
        n_epochs=500,
        seed=42,
        progress_bar=False,
    )
    labels, probabilities = predict_snorkel(model, L_train)
    return model, labels, probabilities


def classification_metrics(gold, predictions):
    """全量口径：弃权计为真实类别的一次漏判（与 benchmark/tools/evaluate.py 保持一致）。"""
    gold = np.asarray(gold, dtype=int)
    predictions = np.asarray(predictions, dtype=int)
    result = {
        "n_samples": int(len(gold)),
        "accuracy": float((gold == predictions).mean()) if len(gold) else None,
    }
    for label, name in enumerate(CLASS_NAMES):
        tp = int(((gold == label) & (predictions == label)).sum())
        fp = int(((gold != label) & (predictions == label)).sum())
        fn = int(((gold == label) & (predictions != label)).sum())
        result[name] = {
            "support": int((gold == label).sum()),
            "precision": tp / (tp + fp) if tp + fp else 0.0,
            "recall": tp / (tp + fn) if tp + fn else 0.0,
            "f1": 2 * tp / (2 * tp + fp + fn) if 2 * tp + fp + fn else 0.0,
        }
    result["macro_f1"] = (result["ham"]["f1"] + result["spam"]["f1"]) / 2
    return result


def evaluate_predictions(gold, predictions, method):
    gold = np.asarray(gold, dtype=int)
    predictions = np.asarray(predictions, dtype=int)
    covered = predictions != -1
    return {
        "method": method,
        "n_samples": int(len(gold)),
        "n_labeled": int(covered.sum()),
        "n_abstained": int((~covered).sum()),
        "coverage": float(covered.mean()),
        "correct": int((gold == predictions).sum()),
        "incorrect_labeled": int(((gold != predictions) & covered).sum()),
        "all_samples": classification_metrics(gold, predictions),
        "covered_only": classification_metrics(gold[covered], predictions[covered]),
        "confusion": {
            actual_name: {
                predicted_name: int(((gold == actual) & (predictions == predicted)).sum())
                for predicted, predicted_name in [(0, "ham"), (1, "spam"), (-1, "abstain")]
            }
            for actual, actual_name in enumerate(CLASS_NAMES)
        },
    }


def vote_stats(L, predictions):
    covered = (L != -1).any(axis=1)
    conflict = (L == 0).any(axis=1) & (L == 1).any(axis=1)
    return {
        "n_samples": int(len(L)),
        "n_labeled": int((predictions != -1).sum()),
        "n_abstained": int((predictions == -1).sum()),
        "lf_coverage": float(covered.mean()),
        "coverage": float((predictions != -1).mean()),
        "conflict_rate": float(conflict.mean()),
    }


def load_source_lf_quality(transfer_dir, config):
    """读取源域 lf_quality.csv（若存在），便于对照单条 LF 的跨域迁移表现。"""
    rel = config.get("source_lf_quality")
    if not rel:
        return {}
    path = (Path(transfer_dir) / rel).resolve()
    if not path.is_file():
        return {}
    rows = read_csv(path)
    return {row["LF"]: row for row in rows if "LF" in row}


def lf_transfer_quality(lf_names, valid_gold, test_gold, matrices, source_quality):
    """统计每条源域 LF 在目标域上的触发覆盖、投票方向、验证/测试准确率与迁移状态。"""
    L_train, L_valid, L_test = matrices["train"], matrices["valid"], matrices["test"]
    other_ham = (L_train == 0).any(axis=1)
    other_spam = (L_train == 1).any(axis=1)
    records = []
    for i, name in enumerate(lf_names):
        tr_col, va_col, te_col = L_train[:, i], L_valid[:, i], L_test[:, i]
        va_mask, te_mask = va_col != -1, te_col != -1
        tr_cov = float((tr_col != -1).mean())
        te_cov = float(te_mask.mean())
        va_acc = float((va_col[va_mask] == valid_gold[va_mask]).mean()) if va_mask.any() else None
        te_acc = float((te_col[te_mask] == test_gold[te_mask]).mean()) if te_mask.any() else None
        conflict = ((tr_col == 0) & other_spam) | ((tr_col == 1) & other_ham)

        tr_ham, tr_spam = int((tr_col == 0).sum()), int((tr_col == 1).sum())
        if tr_ham > 0 and tr_spam > 0:
            polarity = "mixed"
        elif tr_spam > 0:
            polarity = "spam"
        elif tr_ham > 0:
            polarity = "ham"
        else:
            polarity = "none"

        if tr_cov == 0.0 and not te_mask.any():
            status = "休眠未触发"
        elif te_acc is not None and te_acc >= 0.80:
            status = "有效迁移"
        elif te_acc is not None and te_acc < 0.60:
            status = "域偏移失配"
        else:
            status = "低频或中等迁移"

        src = source_quality.get(name, {})
        records.append({
            "lf_name": name,
            "polarity": polarity,
            "source_valid_accuracy": src.get("验证集投票准确率", "—"),
            "source_train_coverage": src.get("训练覆盖率", "—"),
            "valid_votes": int(va_mask.sum()),
            "valid_accuracy": va_acc,
            "test_votes": int(te_mask.sum()),
            "test_coverage": te_cov,
            "test_accuracy": te_acc,
            "train_coverage": tr_cov,
            "train_conflict_rate": float(conflict.mean()),
            "transfer_status": status,
        })
    return records


def summarize_metrics(metrics):
    info = metrics["label_model"]
    result = {
        "schema_version": 2,
        "lf_version": metrics["lf_version"],
        "aggregator": metrics["aggregator"],
        "n_lfs": metrics["n_lfs"],
        "transfer": metrics["transfer"],
        "data_split": metrics["data_split"],
        "label_model": {
            key: info[key]
            for key in (
                "library", "version", "n_epochs", "seed",
                "class_balance", "class_balance_source", "class_balance_sample_count",
            )
            if key in info
        },
        "train": metrics["train"],
    }
    for split in ("valid", "test"):
        item = metrics[split]
        full, covered = item["all_samples"], item["covered_only"]
        result[split] = {
            key: item[key]
            for key in (
                "n_samples", "n_labeled", "n_abstained", "correct",
                "incorrect_labeled", "lf_coverage", "coverage", "conflict_rate",
            )
        }
        result[split]["all_samples"] = {
            "accuracy": full["accuracy"],
            "macro_f1": full["macro_f1"],
            **{
                label: {k: full[label][k] for k in ("precision", "recall", "f1")}
                for label in CLASS_NAMES
            },
        }
        result[split]["covered_only"] = {
            key: covered[key] for key in ("accuracy", "macro_f1")
        }
        result[split]["confusion"] = item["confusion"]
    return result


def render_aggregator_report(metrics):
    direction = metrics["transfer"]["direction"]
    lines = [
        f"# {direction} · {metrics['lf_version']} · {metrics['aggregator']} · {metrics['n_lfs']} LF",
        "",
        "| 指标 | 训练集 | 验证集 | 测试集 |",
        "| --- | ---: | ---: | ---: |",
    ]

    def score(item, group, key):
        return percent(item[group][key]) if group in item else "—"

    rows = [
        ("样本数", lambda s: s["n_samples"]),
        ("输出数", lambda s: s["n_labeled"]),
        ("弃权数", lambda s: s["n_abstained"]),
        ("正确 / 错误", lambda s: f"{s['correct']} / {s['incorrect_labeled']}" if "correct" in s else "—"),
        ("LF 覆盖率", lambda s: percent(s["lf_coverage"])),
        ("输出覆盖率", lambda s: percent(s["coverage"])),
        ("全量准确率", lambda s: score(s, "all_samples", "accuracy")),
        ("全量 Macro-F1", lambda s: score(s, "all_samples", "macro_f1")),
        ("已覆盖准确率", lambda s: score(s, "covered_only", "accuracy")),
        ("已覆盖 Macro-F1", lambda s: score(s, "covered_only", "macro_f1")),
        ("LF 冲突率", lambda s: percent(s["conflict_rate"])),
    ]
    for title, getter in rows:
        lines.append("| " + " | ".join([title, *(str(getter(metrics[s])) for s in ("train", "valid", "test"))]) + " |")

    lines.extend([
        "",
        "## 分类指标",
        "",
        "| 类别及指标 | 验证集全量 | 验证集已覆盖 | 测试集全量 | 测试集已覆盖 |",
        "| --- | ---: | ---: | ---: | ---: |",
    ])
    for label, title in zip(CLASS_NAMES, CLASS_TITLES):
        for key, col_name in (("precision", "Precision"), ("recall", "Recall"), ("f1", "F1")):
            vals = [
                percent(metrics[split][group][label][key])
                for split in ("valid", "test")
                for group in ("all_samples", "covered_only")
            ]
            lines.append(f"| {title} {col_name} | " + " | ".join(vals) + " |")
    lines.extend(["", "[LF 投票](../results/lf_votes.csv) · [LF 迁移质量](../results/lf_quality.csv)", ""])
    return "\n".join(lines)


def save_shared_results(output_dir, lf_names, splits, matrices, quality, transfer_meta):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "transfer_meta.json").write_text(
        json.dumps(transfer_meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    with (output_dir / "lf_votes.csv").open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["split", "id", *lf_names])
        for split, rows in splits.items():
            writer.writerows([split, row["id"], *votes] for row, votes in zip(rows, matrices[split]))
    header = [
        "LF", "目标域主倾向", "源域验证准确率", "源域训练覆盖率",
        "目标验证投票数", "目标验证准确率", "目标测试投票数", "目标测试覆盖率",
        "目标测试准确率", "目标训练覆盖率", "目标训练冲突率", "迁移状态",
    ]
    with (output_dir / "lf_quality.csv").open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(header)
        for item in quality:
            writer.writerow([
                item["lf_name"],
                item["polarity"],
                item["source_valid_accuracy"],
                item["source_train_coverage"],
                str(item["valid_votes"]),
                percent(item["valid_accuracy"]),
                str(item["test_votes"]),
                percent(item["test_coverage"]),
                percent(item["test_accuracy"]),
                percent(item["train_coverage"]),
                percent(item["train_conflict_rate"]),
                item["transfer_status"],
            ])


def save_aggregator(transfer_dir, version_name, aggregator, lf_names, splits, matrices,
                    predictions, probabilities, model_info, transfer_meta, model=None):
    metadata = json.loads((data_directory() / "split.json").read_text(encoding="utf-8"))
    metrics = {
        "lf_version": version_name,
        "n_lfs": len(lf_names),
        "aggregator": aggregator,
        "transfer": transfer_meta,
        "data_split": {k: metadata[k] for k in ("dataset", "revision", "counts", "csv_sha256") if k in metadata},
        "label_model": model_info,
    }
    for split in ("valid", "test"):
        gold = np.array([label_id(row["label"]) for row in splits[split]], dtype=int)
        method = "snorkel_label_model" if aggregator == "Snorkel" else "simple_vote"
        metrics[split] = {
            **evaluate_predictions(gold, predictions[split], method),
            **vote_stats(matrices[split], predictions[split]),
        }
    metrics["train"] = vote_stats(matrices["train"], predictions["train"])

    output_dir = Path(transfer_dir) / "versions" / version_name / aggregator
    output_dir.mkdir(parents=True, exist_ok=True)
    if model is not None:
        model.save(str(output_dir / "snorkel_model.pkl"))
    (output_dir / "metrics.json").write_text(
        json.dumps(summarize_metrics(metrics), ensure_ascii=False, indent=2, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    with (output_dir / "weak_labels.csv").open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["split", "id", "text", "weak_label", "p_ham", "p_spam"])
        for split, rows in splits.items():
            for row, pred, prob in zip(rows, predictions[split], probabilities[split]):
                writer.writerow([split, row["id"], row["text"], LABELS[int(pred)], f"{prob[0]:.6f}", f"{prob[1]:.6f}"])
    (output_dir / "report.md").write_text(render_aggregator_report(metrics), encoding="utf-8")
    return metrics


def run_transfer_weak_labels(transfer_dir=TRANSFER_DIR, source_lfs=None, sync_source=False):
    """在目标域上运行源域标注脚本，生成 Snorkel 与 simple_vote 弱标签及完整评估结果。"""
    transfer_dir = Path(transfer_dir).resolve()
    config = load_config()
    provenance = sync_source_lfs(transfer_dir, source_lfs=source_lfs, force=sync_source)
    version_name = provenance["transfer_version"]
    version_dir = transfer_dir / "versions" / version_name

    lfs = load_lfs(version_dir / "lfs.py")
    lf_names = [lf.__name__ for lf in lfs]
    splits = load_data(transfer_dir)
    matrices = {split: apply_lfs(rows, lfs) for split, rows in splits.items()}

    valid_gold = np.array([label_id(row["label"]) for row in splits["valid"]], dtype=int)
    test_gold = np.array([label_id(row["label"]) for row in splits["test"]], dtype=int)
    source_quality = load_source_lf_quality(transfer_dir, config)
    quality = lf_transfer_quality(lf_names, valid_gold, test_gold, matrices, source_quality)

    transfer_meta = {
        "experiment": config["experiment"],
        "direction": config["direction"],
        "source_dataset": config["source_dataset"],
        "source_version": config["source_version"],
        "target_dataset": config["target_dataset"],
        "target_reference_version": config["target_reference_version"],
        **provenance,
    }
    save_shared_results(version_dir / "results", lf_names, splits, matrices, quality, transfer_meta)

    results = {}

    # 1. simple_vote（多数投票）
    mv_preds, mv_probs = {}, {}
    for split, matrix in matrices.items():
        mv_preds[split], mv_probs[split] = simple_vote(matrix)
    mv_info = {
        "library": "simple_vote",
        "fit_split": None,
        "gold_used_for_fit": False,
        "validation_gold_usage": "evaluation_only",
        "class_balance_source": "not_used",
        "probability_class_order": list(CLASS_NAMES),
        "lf_names": lf_names,
        "tie_break_policy": "abstain",
        "all_abstain_policy": "abstain",
    }
    results["simple_vote"] = save_aggregator(
        transfer_dir, version_name, "simple_vote", lf_names, splits, matrices,
        mv_preds, mv_probs, mv_info, transfer_meta,
    )

    # 2. Snorkel LabelModel（验证集仅用于估计目标域类别先验）
    class_balance = estimate_class_balance(valid_gold)
    model, train_preds, train_probs = snorkel_aggregate(matrices["train"], class_balance)
    sn_preds, sn_probs = {"train": train_preds}, {"train": train_probs}
    for split in ("valid", "test"):
        sn_preds[split], sn_probs[split] = predict_snorkel(model, matrices[split])
    try:
        snorkel_ver = pkg_version("snorkel")
    except PackageNotFoundError:
        snorkel_ver = "unknown"
    sn_info = {
        "library": "snorkel",
        "version": snorkel_ver,
        "device": "cpu",
        "n_epochs": 500,
        "seed": 42,
        "fit_split": "train",
        "validation_gold_usage": "class_balance_only",
        "class_balance_source": "valid",
        "class_balance_sample_count": int(len(valid_gold)),
        "class_balance": model.p.tolist(),
        "probability_class_order": list(CLASS_NAMES),
        "lf_names": lf_names,
    }
    results["Snorkel"] = save_aggregator(
        transfer_dir, version_name, "Snorkel", lf_names, splits, matrices,
        sn_preds, sn_probs, sn_info, transfer_meta, model=model,
    )

    return {"version": version_name, "aggregators": results, "lf_quality": quality, "transfer_meta": transfer_meta}


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-lfs", type=Path, help="覆盖 config.json 中的源域 lfs.py 路径")
    parser.add_argument("--sync-source", action="store_true", help="强制从源域重新复制 lfs.py 到 versions/v1/lfs.py")
    args = parser.parse_args()
    out = run_transfer_weak_labels(source_lfs=args.source_lfs, sync_source=args.sync_source)
    meta = out["transfer_meta"]
    for aggregator, metrics in out["aggregators"].items():
        test = metrics["test"]
        print(
            f"[{meta['direction']}] {out['version']} / {aggregator}: "
            f"LF Cov={percent(test['lf_coverage'])}, Out Cov={percent(test['coverage'])}, "
            f"Full Acc={percent(test['all_samples']['accuracy'])}, "
            f"Full Macro-F1={percent(test['all_samples']['macro_f1'])}, "
            f"Cov Acc={percent(test['covered_only']['accuracy'])}",
            flush=True,
        )


if __name__ == "__main__":
    main()
