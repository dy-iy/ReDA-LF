"""汇总 dev100 下 5 个任务的最终接受版指标，并与 benchmark（完整开发集）自动对比生成 dev_summary.md。"""

import json
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True

DEV_ROOT = Path(__file__).resolve().parent
BENCHMARK_ROOT = DEV_ROOT.parent / "benchmark"
DEV_SIZE = 100
TASKS = ("SMS", "Yelp", "AGnews", "IMDb", "Youtube_Collusion_Scam")


def pct(value):
    return "—" if value is None else f"{value:.2%}"


def delta_pp(cur, ref):
    if cur is None or ref is None:
        return "—"
    d = (cur - ref) * 100.0
    return f"{'+' if d >= 0 else ''}{d:.2f} pp"


def best_accepted_version(task_dir: Path, agg="simple_vote"):
    """与 train_logistic.py 一致：优先按验证集全量 Macro-F1 选择最优未拒绝版本。"""
    vers_dir = task_dir / "versions"
    if not vers_dir.is_dir():
        return None
    vers = sorted(
        (p for p in vers_dir.iterdir() if p.is_dir() and re.fullmatch(r"v[1-9]\d*", p.name)),
        key=lambda p: int(p.name[1:]),
    )
    best, best_score = None, -1.0
    for p in vers:
        if (p / "rejected.json").is_file():
            continue
        mpath = p / agg / "metrics.json"
        if not mpath.is_file():
            continue
        m = json.loads(mpath.read_text(encoding="utf-8"))
        val_f1 = m.get("valid", {}).get("all_samples", {}).get("macro_f1", -1.0)
        if val_f1 > best_score:
            best, best_score = p, val_f1
    return best


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else None


def collect_task(task_dir: Path, agg="simple_vote"):
    ver_dir = best_accepted_version(task_dir, agg)
    if ver_dir is None:
        return None
    weak = read_json(ver_dir / agg / "metrics.json")
    lr = read_json(ver_dir / agg / "tfidf_lr_results" / "metrics.json")
    bert = read_json(ver_dir / agg / "bert_base_cased_results" / "metrics.json")
    return {
        "version": ver_dir.name,
        "lf_coverage": weak["test"]["lf_coverage"] if weak else None,
        "weak_f1": weak["test"]["all_samples"]["macro_f1"] if weak else None,
        "weak_acc": weak["test"]["all_samples"]["accuracy"] if weak else None,
        "lr_f1": lr["test"]["macro_f1"] if lr and "test" in lr else None,
        "lr_acc": lr["test"]["accuracy"] if lr and "test" in lr else None,
        "bert_f1": bert["test"]["macro_f1"] if bert and "test" in bert else None,
        "bert_acc": bert["test"]["accuracy"] if bert and "test" in bert else None,
    }


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")

    summary = {"dev_size": DEV_SIZE, "tasks": {}}
    lines = [
        f"# dev{DEV_SIZE} 低开发集鲁棒性实验汇总（开发集规模 = {DEV_SIZE} 条）",
        "",
        "## 1. 简单投票（simple_vote）+ TF-IDF+LR 与完整开发集（benchmark）对比",
        "",
        "| 任务 | dev100 版本 | dev100 LF覆盖率 | dev100 LR Macro-F1 / Acc | Full dev LR Macro-F1 / Acc | 差值 Δ（Macro-F1 / Acc） |",
        "| :--- | :---: | :---: | :---: | :---: | :---: |",
    ]

    lr_f1s, lr_accs, ref_f1s, ref_accs = [], [], [], []
    for task in TASKS:
        cur = collect_task(DEV_ROOT / task, "simple_vote")
        ref = collect_task(BENCHMARK_ROOT / task, "simple_vote")
        summary["tasks"][task] = {"dev": cur, "full_benchmark": ref}

        c_ver = cur["version"] if cur else "待跑"
        c_cov = pct(cur["lf_coverage"]) if cur else "—"
        c_lr = f"{pct(cur['lr_f1'])} / {pct(cur['lr_acc'])}" if cur and cur["lr_f1"] is not None else "待跑 LR"
        r_lr = f"{pct(ref['lr_f1'])} / {pct(ref['lr_acc'])}" if ref and ref["lr_f1"] is not None else "—"
        d_lr = (
            f"{delta_pp(cur['lr_f1'], ref['lr_f1'])} / {delta_pp(cur['lr_acc'], ref['lr_acc'])}"
            if cur and ref and cur["lr_f1"] is not None and ref["lr_f1"] is not None
            else "—"
        )
        lines.append(f"| **{task}** | {c_ver} | {c_cov} | {c_lr} | {r_lr} | {d_lr} |")
        if cur and cur["lr_f1"] is not None and ref and ref["lr_f1"] is not None:
            lr_f1s.append(cur["lr_f1"])
            lr_accs.append(cur["lr_acc"])
            ref_f1s.append(ref["lr_f1"])
            ref_accs.append(ref["lr_acc"])

    if lr_f1s:
        c_mf1 = sum(lr_f1s) / len(lr_f1s)
        c_macc = sum(lr_accs) / len(lr_accs)
        r_mf1 = sum(ref_f1s) / len(ref_f1s)
        r_macc = sum(ref_accs) / len(ref_accs)
        lines.append(
            f"| **Avg. ({len(lr_f1s)}/{len(TASKS)})** | — | — | {c_mf1:.2%} / {c_macc:.2%} | "
            f"{r_mf1:.2%} / {r_macc:.2%} | {delta_pp(c_mf1, r_mf1)} / {delta_pp(c_macc, r_macc)} |"
        )

    out_md = DEV_ROOT / "dev_summary.md"
    out_json = DEV_ROOT / "dev_summary.json"
    out_md.write_text("\n".join(lines) + "\n", encoding="utf-8")
    out_json.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"已生成汇总报告：{out_md}")


if __name__ == "__main__":
    main()
