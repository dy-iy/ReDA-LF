"""一键运行 YouTube -> SMS 标注脚本泛化性分析（弱标签迁移 -> TF-IDF+LR -> 可选 BERT -> 汇总报告）。"""

import argparse
from pathlib import Path
import sys

sys.dont_write_bytecode = True

TRANSFER_DIR = Path(__file__).resolve().parent
TOOLS_DIR = TRANSFER_DIR / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from report import generate_report
from runner import run_transfer_weak_labels
from task import load_config
from train_bert import main as run_bert_main
from train_logistic import train_logistic_for_aggregator


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-lfs", type=Path, help="自定义源域 lfs.py 路径（默认读取 config.json）")
    parser.add_argument("--sync-source", action="store_true", help="强制从源域重新复制 lfs.py 到 versions/v1/lfs.py")
    parser.add_argument("--aggregators", nargs="+", choices=("Snorkel", "simple_vote"), default=["Snorkel", "simple_vote"])
    parser.add_argument("--only-weak", action="store_true", help="仅运行弱标签迁移评估与报告汇总")
    parser.add_argument("--only-lr", action="store_true", help="仅运行 TF-IDF+LR 下游训练与报告汇总（需已有弱标签）")
    parser.add_argument("--only-report", action="store_true", help="仅重新生成汇总报告 report.md 与 summary.json")
    parser.add_argument("--with-bert", action="store_true", help="追加运行 bert-base-cased 下游微调")
    parser.add_argument("--bert-args", nargs=argparse.REMAINDER, default=[], help="透传给 train_bert.py 的额外参数，例如 --device cuda --model-path ...")
    return parser.parse_args()


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    args = parse_args()
    config = load_config()
    version_name = config.get("transfer_version", "v1")

    if not args.only_report:
        if not args.only_lr:
            print(f"=== [1/3] 运行跨领域弱标签迁移评估：{config['direction']} ===", flush=True)
            run_transfer_weak_labels(
                transfer_dir=TRANSFER_DIR,
                source_lfs=args.source_lfs,
                sync_source=args.sync_source,
            )

        if not args.only_weak:
            print(f"\n=== [2/3] 训练目标域下游 TF-IDF + LR（{config['target_dataset']}）===", flush=True)
            for agg in args.aggregators:
                train_logistic_for_aggregator(TRANSFER_DIR, version_name, agg)

            if args.with_bert:
                print(f"\n=== [3/3] 训练目标域下游 BERT（{config['target_dataset']}）===", flush=True)
                bert_argv = ["--version", version_name, "--aggregators", *args.aggregators, *args.bert_args]
                run_bert_main(argv=bert_argv)

    print("\n=== 生成迁移对比汇总报告 ===", flush=True)
    report_path, _ = generate_report(TRANSFER_DIR)
    print(f"完成！汇总报告位于：{report_path}", flush=True)


if __name__ == "__main__":
    main()
