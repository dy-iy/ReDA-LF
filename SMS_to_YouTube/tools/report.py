"""汇总跨领域迁移实验结果，与目标域原域脚本对照，生成 report.md 与 summary.json。"""

import argparse
from collections import Counter
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True

if __package__:
    from .data import read_csv
    from .task import TRANSFER_DIR, load_config
else:
    from data import read_csv
    from task import TRANSFER_DIR, load_config


def pct(value):
    return "—" if value is None else f"{value:.2%}"


def delta_pp(transferred, reference):
    if transferred is None or reference is None:
        return "—"
    diff = (transferred - reference) * 100.0
    sign = "+" if diff >= 0 else ""
    return f"{sign}{diff:.2f} pp"


def read_json_if_exists(path):
    path = Path(path)
    if not path.is_file():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def collect_version_bundle(version_dir, aggregators=("simple_vote", "Snorkel")):
    """收集单个版本目录下的弱标签、TF-IDF+LR 与 BERT（若已运行）核心测试集指标。"""
    version_dir = Path(version_dir)
    bundle = {}
    for agg in aggregators:
        agg_dir = version_dir / agg
        weak = read_json_if_exists(agg_dir / "metrics.json")
        lr = read_json_if_exists(agg_dir / "tfidf_lr_results" / "metrics.json")
        bert = read_json_if_exists(agg_dir / "bert_base_cased_results" / "metrics.json")

        item = {"weak": None, "tfidf_lr": None, "bert": None}
        if weak and "test" in weak:
            test = weak["test"]
            item["weak"] = {
                "n_lfs": weak.get("n_lfs"),
                "train_labeled": weak.get("train", {}).get("n_labeled"),
                "train_total": weak.get("train", {}).get("n_samples"),
                "lf_coverage": test.get("lf_coverage"),
                "coverage": test.get("coverage"),
                "conflict_rate": test.get("conflict_rate"),
                "full_accuracy": test["all_samples"].get("accuracy"),
                "full_macro_f1": test["all_samples"].get("macro_f1"),
                "covered_accuracy": test["covered_only"].get("accuracy"),
                "covered_macro_f1": test["covered_only"].get("macro_f1"),
            }
        if lr:
            if lr.get("status") == "skipped_single_class":
                item["tfidf_lr"] = {"status": "skipped_single_class", "reason": lr.get("reason")}
            elif "test" in lr:
                item["tfidf_lr"] = {
                    "status": "completed",
                    "accuracy": lr["test"].get("accuracy"),
                    "macro_f1": lr["test"].get("macro_f1"),
                    "spam_f1": lr["test"].get("spam", {}).get("f1"),
                    "best_C": lr.get("config", {}).get("logistic_regression", {}).get("C"),
                }
        if bert and "test" in bert:
            item["bert"] = {
                "status": "completed",
                "accuracy": bert["test"].get("accuracy"),
                "macro_f1": bert["test"].get("macro_f1"),
                "spam_f1": bert["test"].get("spam", {}).get("f1"),
            }
        bundle[agg] = item
    return bundle


def fmt_pair(f1_val, acc_val):
    if f1_val is None or acc_val is None:
        return "—"
    return f"{f1_val:.2%} / {acc_val:.2%}"


def generate_report(transfer_dir=TRANSFER_DIR):
    transfer_dir = Path(transfer_dir).resolve()
    config = load_config()
    version_name = config.get("transfer_version", "v1")
    transfer_ver_dir = transfer_dir / "versions" / version_name
    ref_ver_dir = (transfer_dir / config["target_reference_dir"]).resolve()

    transfer_bundle = collect_version_bundle(transfer_ver_dir)
    ref_bundle = collect_version_bundle(ref_ver_dir) if ref_ver_dir.is_dir() else {}

    quality_path = transfer_ver_dir / "results" / "lf_quality.csv"
    lf_rows = read_csv(quality_path) if quality_path.is_file() else []
    status_counts = Counter(row["迁移状态"] for row in lf_rows) if lf_rows else Counter()

    summary = {
        "experiment": config["experiment"],
        "direction": config["direction"],
        "source": f"{config['source_dataset']} ({config['source_version']})",
        "target": config["target_dataset"],
        "target_reference": f"{config['target_dataset']} ({config['target_reference_version']})",
        "transferred": transfer_bundle,
        "reference": ref_bundle,
        "lf_status_counts": dict(status_counts),
    }
    (transfer_dir / "summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    lines = [
        f"# {config['direction']} 标注脚本泛化性分析报告",
        "",
        f"- **源域脚本**：`{config['source_dataset']} {config['source_version']}`（`{config['source_lfs']}`）",
        f"- **目标域数据**：`{config['target_dataset']}` 固定划分（`data/{config['target_dataset']}/`）",
        f"- **目标域原域参照**：`{config['target_dataset']} {config['target_reference_version']}`（`{config['target_reference_dir']}`）",
        "",
        "## 1. 主对比表（对齐论文 5.2.4 节）",
        "",
        "| 聚合方式 | 脚本来源 | 测试集 LF 覆盖率 | 输出覆盖率 / 冲突率 | 弱标签 Full F1 / Acc | 已覆盖 Acc | TF-IDF+LR（Macro-F1 / Acc） | BERT（Macro-F1 / Acc） |",
        "| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]

    for agg, agg_title in (("simple_vote", "MV (simple_vote)"), ("Snorkel", "Snorkel")):
        t_item = transfer_bundle.get(agg, {})
        r_item = ref_bundle.get(agg, {})

        for label, item in (
            (f"{config['source_dataset']} {config['source_version']} 直接迁移", t_item),
            (f"{config['target_dataset']} {config['target_reference_version']} 原域参照", r_item),
        ):
            w = item.get("weak") or {}
            lr = item.get("tfidf_lr") or {}
            bt = item.get("bert") or {}
            lr_str = "跳过(单类)" if lr.get("status") == "skipped_single_class" else fmt_pair(lr.get("macro_f1"), lr.get("accuracy"))
            bt_str = fmt_pair(bt.get("macro_f1"), bt.get("accuracy"))
            lines.append(
                f"| {agg_title} | {label} | {pct(w.get('lf_coverage'))} | "
                f"{pct(w.get('coverage'))} / {pct(w.get('conflict_rate'))} | "
                f"{fmt_pair(w.get('full_macro_f1'), w.get('full_accuracy'))} | "
                f"{pct(w.get('covered_accuracy'))} | {lr_str} | {bt_str} |"
            )

        # 差值行（迁移 - 原域）
        tw, rw = t_item.get("weak") or {}, r_item.get("weak") or {}
        tlr, rlr = t_item.get("tfidf_lr") or {}, r_item.get("tfidf_lr") or {}
        tbt, rbt = t_item.get("bert") or {}, r_item.get("bert") or {}
        lines.append(
            f"| {agg_title} | **差值 Δ（迁移 − 原域）** | {delta_pp(tw.get('lf_coverage'), rw.get('lf_coverage'))} | "
            f"{delta_pp(tw.get('coverage'), rw.get('coverage'))} / {delta_pp(tw.get('conflict_rate'), rw.get('conflict_rate'))} | "
            f"{delta_pp(tw.get('full_macro_f1'), rw.get('full_macro_f1'))} / {delta_pp(tw.get('full_accuracy'), rw.get('full_accuracy'))} | "
            f"{delta_pp(tw.get('covered_accuracy'), rw.get('covered_accuracy'))} | "
            f"{delta_pp(tlr.get('macro_f1'), rlr.get('macro_f1'))} / {delta_pp(tlr.get('accuracy'), rlr.get('accuracy'))} | "
            f"{delta_pp(tbt.get('macro_f1'), rbt.get('macro_f1'))} / {delta_pp(tbt.get('accuracy'), rbt.get('accuracy'))} |"
        )

    lines.extend([
        "",
        "## 2. 单条源域 LF 跨领域迁移诊断",
        "",
    ])
    if lf_rows:
        summary_parts = [f"{k}：{v} 条" for k, v in status_counts.items()]
        lines.append(f"共 {len(lf_rows)} 条源域 LF：" + "；".join(summary_parts) + "。")
        lines.extend([
            "",
            "| LF | 目标倾向 | 源域验证准确率 | 源域训练覆盖 | 目标训练覆盖 | 目标测试投票数 | 目标测试准确率 | 目标训练冲突率 | 迁移状态 |",
            "| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: |",
        ])
        sorted_rows = sorted(
            lf_rows,
            key=lambda r: float(r["目标训练覆盖率"].rstrip("%")) if r["目标训练覆盖率"].endswith("%") else -1.0,
            reverse=True,
        )
        for row in sorted_rows:
            lines.append(
                f"| `{row['LF']}` | {row['目标域主倾向']} | {row['源域验证准确率']} | {row['源域训练覆盖率']} | "
                f"{row['目标训练覆盖率']} | {row['目标测试投票数']} | {row['目标测试准确率']} | "
                f"{row['目标训练冲突率']} | {row['迁移状态']} |"
            )
    else:
        lines.append("尚未生成 `lf_quality.csv`，请先运行 `python run_transfer.py`。")

    report_path = transfer_dir / "report.md"
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return report_path, summary


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    report_path, _ = generate_report(TRANSFER_DIR)
    print(f"已生成跨领域迁移汇总报告：{report_path}", flush=True)


if __name__ == "__main__":
    main()
