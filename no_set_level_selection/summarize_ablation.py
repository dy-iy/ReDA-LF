"""汇总 no_set_level_selection（w/o Set-Level Selection）消融实验结果，并与 benchmark 同口径对比。

输出内容：
1. 与论文 5.3.1 节同格式的 7 任务结果表（LF覆盖率、Accuracy、Macro-F1、Token消耗、总耗时）
2. 与 benchmark（前 4 轮同预算 / 最终收敛版）的冲突率、通过率、覆盖率与下游性能对比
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
PAPER_TASKS = ("SMS", "YouTube", "IMDb", "Yelp", "AGnews", "EDOS", "Youtube_Collusion_Scam")
ALL_TASKS = (*PAPER_TASKS, "CHECKED")


def pct(value):
    return "—" if value is None else f"{value:.2%}"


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


def sorted_versions(task_dir: Path):
    vers_dir = task_dir / "versions"
    if not vers_dir.is_dir():
        return []
    return sorted(
        (p for p in vers_dir.iterdir() if p.is_dir() and re.fullmatch(r"v[1-9]\d*", p.name)),
        key=lambda p: int(p.name[1:]),
    )


def parse_report_totals(task_dir: Path):
    report_path = task_dir / "report.md"
    if not report_path.is_file():
        return None, None
    text = report_path.read_text(encoding="utf-8")
    m_tok = re.search(r"累计\s*([\d,]+)\s*Token", text)
    m_tim = re.search(r"累计有效迭代耗时\s*([\d.]+)s", text)
    tok = int(m_tok.group(1).replace(",", "")) if m_tok else None
    tim = float(m_tim.group(1)) if m_tim else None
    return tok, tim


def collect_task(task_dir: Path, agg="simple_vote", max_version_num: int | None = None):
    vers = sorted_versions(task_dir)
    if max_version_num is not None:
        vers = [p for p in vers if int(p.name[1:]) <= max_version_num]
    if not vers:
        return None

    accepted = [p for p in vers if not was_rejected(p) and (p / agg / "metrics.json").is_file()]
    if not accepted:
        return None
    best_dir = accepted[-1]

    weak = read_json(best_dir / agg / "metrics.json")
    lr = read_json(best_dir / agg / "tfidf_lr_results" / "metrics.json")
    bert = read_json(best_dir / agg / "bert_base_cased_results" / "metrics.json")

    candidates = [p for p in vers if p.name != "v1" and (p / agg / "metrics.json").is_file()]
    n_rounds = len(candidates)
    n_accepted = sum(1 for p in candidates if not was_rejected(p))
    tok, tim = parse_report_totals(task_dir)

    return {
        "version": best_dir.name,
        "n_rounds": n_rounds,
        "n_accepted": n_accepted,
        "accept_rate": (n_accepted / n_rounds) if n_rounds > 0 else None,
        "lf_coverage": weak["test"]["lf_coverage"],
        "output_coverage": weak["test"]["coverage"],
        "conflict_rate_test": weak["test"]["conflict_rate"],
        "conflict_rate_train": weak["train"]["conflict_rate"],
        "weak_f1": weak["test"]["all_samples"]["macro_f1"],
        "lr_acc": lr["test"]["accuracy"] if lr and "test" in lr else None,
        "lr_f1": lr["test"]["macro_f1"] if lr and "test" in lr else None,
        "bert_acc": bert["test"]["accuracy"] if bert and "test" in bert else None,
        "bert_f1": bert["test"]["macro_f1"] if bert and "test" in bert else None,
        "total_tokens": tok,
        "total_time_s": tim,
    }


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--aggregator", default="simple_vote", choices=("simple_vote", "Snorkel"))
    args = parser.parse_args()
    agg = args.aggregator

    summary = {"ablation": "w/o Set-Level Selection", "aggregator": agg, "tasks": {}}
    cur_map = {}
    ref4_map = {}
    for ds in ALL_TASKS:
        cur_map[ds] = collect_task(ABLATION_ROOT / ds, agg)
        ref4_map[ds] = collect_task(BENCHMARK_ROOT / ds, agg, max_version_num=5)
        summary["tasks"][ds] = {"no_set_level_selection": cur_map[ds], "benchmark_4r": ref4_map[ds]}

    lines = [
        f"# w/o Set-Level Selection（移除集合级组合优化）消融实验汇总（{agg}）",
        "",
        "## 1. 7 任务汇总表（与论文 5.3.1 同口径）",
        "",
        "| 指标 | " + " | ".join(PAPER_TASKS) + " |",
        "| :--- | " + " | ".join([":---:"] * len(PAPER_TASKS)) + " |",
        "| LF覆盖率 | " + " | ".join(pct(cur_map[t]["lf_coverage"]) if cur_map[t] else "—" for t in PAPER_TASKS) + " |",
        "| Accuracy | " + " | ".join(pct(cur_map[t]["lr_acc"]) if cur_map[t] else "—" for t in PAPER_TASKS) + " |",
        "| Macro-F1 | " + " | ".join(pct(cur_map[t]["lr_f1"]) if cur_map[t] else "—" for t in PAPER_TASKS) + " |",
        "| Token消耗 | "
        + " | ".join(
            f"{cur_map[t]['total_tokens']:,}" if cur_map[t] and cur_map[t]["total_tokens"] is not None else "—"
            for t in PAPER_TASKS
        )
        + " |",
        "| 总耗时 | "
        + " | ".join(
            f"{cur_map[t]['total_time_s']:.2f}秒" if cur_map[t] and cur_map[t]["total_time_s"] is not None else "—"
            for t in PAPER_TASKS
        )
        + " |",
        "",
        "## 2. 与 benchmark（前 4 轮同预算）逐任务对比",
        "",
        "| 任务 | 消融版(通过/轮数) | 消融冲突率(train) | Full冲突率(train) | 消融 LR Macro-F1 | Full(4r) LR Macro-F1 | Δ Macro-F1 |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]

    for ds in ALL_TASKS:
        cur = cur_map[ds]
        ref = ref4_map[ds]
        c_ver = f"{cur['version']} ({cur['n_accepted']}/{cur['n_rounds']})" if cur else "待跑"
        c_conf = pct(cur["conflict_rate_train"]) if cur else "—"
        r_conf = pct(ref["conflict_rate_train"]) if ref else "—"
        c_f1 = pct(cur["lr_f1"]) if cur else "—"
        r_f1 = pct(ref["lr_f1"]) if ref else "—"
        d_f1 = delta_pp(cur["lr_f1"], ref["lr_f1"]) if cur and ref else "—"
        lines.append(f"| **{ds}** | {c_ver} | {c_conf} | {r_conf} | {c_f1} | {r_f1} | {d_f1} |")

    lines.append("")
    out_md = ABLATION_ROOT / "ablation_summary.md"
    out_json = ABLATION_ROOT / "ablation_summary.json"
    out_md.write_text("\n".join(lines), encoding="utf-8")
    out_json.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"已生成消融汇总报告：{out_md}")


if __name__ == "__main__":
    main()
