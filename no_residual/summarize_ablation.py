"""汇总 no_residual（w/o Residual Guidance）消融实验结果，并与 benchmark（完整方法）同口径对比。

重点输出论文 4.3.2 节消融关注的 4 项核心指标：
1. LF 覆盖率及每轮新增覆盖量
2. 少数类召回率（按开发集类别样本数自动定位少数类）
3. 下游模型（TF-IDF+LR / BERT）测试集 Macro-F1
4. 每万 Token 带来的净收益提升（ΔQ / 10k tokens）
"""

import argparse
import csv
from fractions import Fraction
import json
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True

ABLATION_ROOT = Path(__file__).resolve().parent
BENCHMARK_ROOT = ABLATION_ROOT.parent / "benchmark"
TASKS = (
    "AGnews",
    "CHECKED",
    "EDOS",
    "IMDb",
    "SMS",
    "Yelp",
    "YouTube",
    "Youtube_Collusion_Scam",
)


def pct(value):
    return "—" if value is None else f"{value:.2%}"


def fmt_float(value, digits=4, signed=False):
    if value is None:
        return "—"
    return f"{value:+.{digits}f}" if signed else f"{value:.{digits}f}"


def delta_pp(cur, ref):
    if cur is None or ref is None:
        return "—"
    d = (cur - ref) * 100.0
    return f"{'+' if d >= 0 else ''}{d:.2f} pp"


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else None


def was_rejected(version_dir: Path) -> bool:
    dec = read_json(version_dir / "results" / "decision.json")
    return bool(dec is not None and dec.get("accepted") is False)


def weak_label_quality(confusion: dict) -> float:
    """与 benchmark/tools/decision.py 完全一致的类别均衡净标注收益 Q(Λ)。"""
    class_keys = list(confusion.keys())
    contributions = []
    for actual in class_keys:
        row = confusion[actual]
        correct = int(row[actual])
        wrong = int(sum(row[p] for p in class_keys if p != actual))
        support = correct + wrong + int(row["abstain"])
        if support <= 0:
            return 0.0
        contributions.append(Fraction(correct - wrong, support))
    return float(sum(contributions) / len(contributions))


def minority_class_key(valid_confusion: dict):
    """按开发集真实类别样本数定位少数类（若均衡则返回最小类标签与 is_balanced=True）。"""
    supports = {}
    for cls, row in valid_confusion.items():
        supports[cls] = int(sum(row.values()))
    min_sup = min(supports.values())
    max_sup = max(supports.values())
    key = min(supports.keys(), key=lambda c: (supports[c], c))
    return key, supports[key], (max_sup - min_sup) <= max(1, int(0.02 * max_sup))


def sorted_versions(task_dir: Path):
    vers_dir = task_dir / "versions"
    if not vers_dir.is_dir():
        return []
    return sorted(
        (p for p in vers_dir.iterdir() if p.is_dir() and re.fullmatch(r"v[1-9]\d*", p.name)),
        key=lambda p: int(p.name[1:]),
    )


def latest_accepted_version(task_dir: Path, agg="simple_vote"):
    """返回最新已接受（非拒绝）且含指定聚合器指标的版本，对应迭代结束保留的 Λ*。"""
    accepted = []
    for p in sorted_versions(task_dir):
        if was_rejected(p):
            continue
        if (p / agg / "metrics.json").is_file():
            accepted.append(p)
    return accepted[-1] if accepted else None


def read_total_tokens(task_dir: Path, max_version_num: int | None = None):
    """读取 tokens.csv 中有效调用总 Token 数（可选按版本号截断）。"""
    path = task_dir / "tokens.csv"
    if not path.is_file():
        return None
    total = 0
    found = False
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            ver = (row.get("版本") or "").strip()
            if max_version_num is not None and re.fullmatch(r"v[1-9]\d*", ver):
                if int(ver[1:]) > max_version_num:
                    continue
            raw_tok = (row.get("总Token") or "").strip()
            if raw_tok.isdigit():
                total += int(raw_tok)
                found = True
    return total if found else None


def collect_task(task_dir: Path, agg="simple_vote"):
    vers = sorted_versions(task_dir)
    if not vers:
        return None
    v1_dir = task_dir / "versions" / "v1"
    v1_metrics = read_json(v1_dir / agg / "metrics.json")
    best_dir = latest_accepted_version(task_dir, agg)
    if best_dir is None or v1_metrics is None:
        return None

    best_metrics = read_json(best_dir / agg / "metrics.json")
    lr = read_json(best_dir / agg / "tfidf_lr_results" / "metrics.json")
    bert = read_json(best_dir / agg / "bert_base_cased_results" / "metrics.json")

    # 统计迭代轮数与每轮新增覆盖量（仅计 v2 起已评估的候选轮）
    candidate_dirs = [p for p in vers if p.name != "v1" and (p / agg / "metrics.json").is_file()]
    n_rounds = len(candidate_dirs)

    # 保留链上的逐轮测试集 LF 覆盖率变化
    accepted_chain = [p for p in vers if not was_rejected(p) and (p / agg / "metrics.json").is_file()]
    cov_v1 = v1_metrics["test"]["lf_coverage"]
    cov_best = best_metrics["test"]["lf_coverage"]
    delta_cov_total = cov_best - cov_v1
    avg_delta_cov_per_round = (delta_cov_total / n_rounds) if n_rounds > 0 else 0.0

    # 少数类召回率
    min_cls, _, is_balanced = minority_class_key(best_metrics["valid"]["confusion"])
    label_map = best_metrics.get("task", {}).get("label_mapping", {})
    min_cls_title = label_map.get(min_cls, min_cls)
    min_recall_v1 = v1_metrics["test"]["all_samples"][min_cls]["recall"]
    min_recall_best = best_metrics["test"]["all_samples"][min_cls]["recall"]

    # 净标注收益 Q 与每万 Token 净收益提升
    q_valid_v1 = weak_label_quality(v1_metrics["valid"]["confusion"])
    q_valid_best = weak_label_quality(best_metrics["valid"]["confusion"])
    delta_q_valid = q_valid_best - q_valid_v1

    q_test_v1 = weak_label_quality(v1_metrics["test"]["confusion"])
    q_test_best = weak_label_quality(best_metrics["test"]["confusion"])
    delta_q_test = q_test_best - q_test_v1

    total_tokens = read_total_tokens(task_dir)
    q_gain_per_10k_valid = (delta_q_valid / (total_tokens / 10000.0)) if total_tokens and total_tokens > 0 else None
    q_gain_per_10k_test = (delta_q_test / (total_tokens / 10000.0)) if total_tokens and total_tokens > 0 else None

    return {
        "version": best_dir.name,
        "n_rounds": n_rounds,
        "n_accepted": max(0, len(accepted_chain) - 1),
        "lf_coverage_v1": cov_v1,
        "lf_coverage": cov_best,
        "delta_cov_total": delta_cov_total,
        "avg_delta_cov_per_round": avg_delta_cov_per_round,
        "minority_class": f"{min_cls}:{min_cls_title}",
        "is_balanced": is_balanced,
        "minority_recall_v1": min_recall_v1,
        "minority_recall": min_recall_best,
        "weak_f1": best_metrics["test"]["all_samples"]["macro_f1"],
        "weak_acc": best_metrics["test"]["all_samples"]["accuracy"],
        "lr_f1": lr["test"]["macro_f1"] if lr and "test" in lr else None,
        "lr_acc": lr["test"]["accuracy"] if lr and "test" in lr else None,
        "bert_f1": bert["test"]["macro_f1"] if bert and "test" in bert else None,
        "bert_acc": bert["test"]["accuracy"] if bert and "test" in bert else None,
        "q_valid_v1": q_valid_v1,
        "q_valid_best": q_valid_best,
        "delta_q_valid": delta_q_valid,
        "q_test_v1": q_test_v1,
        "q_test_best": q_test_best,
        "delta_q_test": delta_q_test,
        "total_tokens": total_tokens,
        "q_gain_per_10k_valid": q_gain_per_10k_valid,
        "q_gain_per_10k_test": q_gain_per_10k_test,
    }


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--aggregator",
        default="simple_vote",
        choices=("simple_vote", "Snorkel"),
        help="汇总聚合器口径（默认 simple_vote）",
    )
    args = parser.parse_args()
    agg = args.aggregator

    summary = {"ablation": "w/o Residual Guidance", "aggregator": agg, "tasks": {}}

    lines = [
        f"# w/o Residual Guidance（移除残差引导）消融实验汇总（{agg}）",
        "",
        "对比基线为 `benchmark/`（完整 ResCo-LF），起点 `v1/lfs.py` 与数据集划分完全一致。",
        "",
        "## 1. LF 覆盖率、每轮新增覆盖量与少数类召回率（测试集）",
        "",
        "| 任务 | 消融版本(轮数) | 消融 LF 覆盖率 (每轮Δ) | Full LF 覆盖率 (每轮Δ) | 少数类 | 消融少数类召回 | Full 少数类召回 | 召回差值 Δ |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]

    sec2 = [
        "",
        "## 2. 下游模型测试集 Macro-F1 与 Token 效率（每万 Token 净收益提升 ΔQ / 10k）",
        "",
        "| 任务 | 消融 LR Macro-F1 | Full LR Macro-F1 | LR Δ | 消融 BERT Macro-F1 | Full BERT Macro-F1 | 消融总 Token | 消融 ΔQ_test / 10k | Full ΔQ_test / 10k |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | ---: | :---: | :---: |",
    ]

    for task in TASKS:
        cur = collect_task(ABLATION_ROOT / task, agg)
        ref = collect_task(BENCHMARK_ROOT / task, agg)
        summary["tasks"][task] = {"no_residual": cur, "full_benchmark": ref}

        c_ver = f"{cur['version']} ({cur['n_rounds']}轮)" if cur else "待跑"
        c_cov = (
            f"{pct(cur['lf_coverage'])} ({cur['avg_delta_cov_per_round']*100:+.2f}pp/轮)"
            if cur
            else "—"
        )
        r_cov = (
            f"{pct(ref['lf_coverage'])} ({ref['avg_delta_cov_per_round']*100:+.2f}pp/轮)"
            if ref
            else "—"
        )
        min_cls = (cur or ref)["minority_class"] if (cur or ref) else "—"
        c_min_rec = pct(cur["minority_recall"]) if cur else "—"
        r_min_rec = pct(ref["minority_recall"]) if ref else "—"
        d_min_rec = delta_pp(cur["minority_recall"], ref["minority_recall"]) if cur and ref else "—"

        lines.append(
            f"| **{task}** | {c_ver} | {c_cov} | {r_cov} | {min_cls} | {c_min_rec} | {r_min_rec} | {d_min_rec} |"
        )

        c_lr = pct(cur["lr_f1"]) if cur else "—"
        r_lr = pct(ref["lr_f1"]) if ref else "—"
        d_lr = delta_pp(cur["lr_f1"], ref["lr_f1"]) if cur and ref else "—"
        c_bert = pct(cur["bert_f1"]) if cur else "—"
        r_bert = pct(ref["bert_f1"]) if ref else "—"
        c_tok = f"{cur['total_tokens']:,}" if cur and cur["total_tokens"] is not None else "—"
        c_eff = fmt_float(cur["q_gain_per_10k_test"], 4, signed=True) if cur else "—"
        r_eff = fmt_float(ref["q_gain_per_10k_test"], 4, signed=True) if ref else "—"

        sec2.append(
            f"| **{task}** | {c_lr} | {r_lr} | {d_lr} | {c_bert} | {r_bert} | {c_tok} | {c_eff} | {r_eff} |"
        )

    lines.extend(sec2)
    lines.append("")

    out_md = ABLATION_ROOT / "ablation_summary.md"
    out_json = ABLATION_ROOT / "ablation_summary.json"
    out_md.write_text("\n".join(lines), encoding="utf-8")
    out_json.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"已生成消融汇总报告：{out_md}")


if __name__ == "__main__":
    main()
