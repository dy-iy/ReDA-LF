"""Joint Agent（单联合智能体，合并双专家为单 Agent）消融实验统一命令行入口。

与完整方法（benchmark/）的严格单变量对照设计：
- 仅将双专家（Coverage Synthesizer ∥ Precision Surgeon）合并为单个 JointAgent：
  在单次 LLM 调用中同时接收残差证据（synthesizer_payload）与问题 LF 外科切片（problematic_lfs），
  直接生成 add / modify / delete 混合候选池
- 严格保持残差证据蒸馏器、多范式合成指南（含长文本/中文提示）、AST 安全校验、
  训练集过拟合门控、双轨稳定性评分、动态贪心子集选择与留一反向剪枝、按需 MicroRepair、
  Snorkel/simple_vote 聚合与外层 ΔQ 验收机制完全一致
"""

import argparse
from pathlib import Path
import shutil
import sys

sys.dont_write_bytecode = True

ROOT_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from core.workflow import ResCoConfig, run_iterations


DATASETS = (
    "AGnews",
    "CHECKED",
    "EDOS",
    "IMDb",
    "SMS",
    "Yelp",
    "YouTube",
    "Youtube_Collusion_Scam",
)


def build_parser(default_dataset=None):
    parser = argparse.ArgumentParser(
        description="ResCo-LF 消融实验：Joint Agent（将双专家合并为单联合智能体，其余模块与 benchmark 完全一致）"
    )
    if default_dataset is None:
        parser.add_argument(
            "--dataset",
            required=True,
            choices=DATASETS,
            help="目标数据集名称",
        )
    parser.add_argument("--version", default="v1", help="起始版本（默认 v1）")
    parser.add_argument("--iterations", type=int, default=4, help="追加迭代轮数（0 表示仅评估当前版本，默认 4）")
    parser.add_argument("--max-lf-changes", type=int, default=5, help="每轮最终保留的最大 LF 改动预算 B（默认 5）")
    parser.add_argument("--acceptance-epsilon", type=float, default=0.01, help="外层验收最小 ΔQ 门槛（默认 0.01）")
    parser.add_argument("--rejection-patience", type=int, default=3, help="连续拒绝提前停止轮数（默认 3）")
    parser.add_argument("--seed", type=int, default=42, help="固定随机种子（默认 42）")
    # 本目录默认合并双专家为单联合智能体（enable_specialists=False），保留其它全部模块与 benchmark 一致
    parser.add_argument(
        "--with-specialists",
        action="store_true",
        help="可选：临时恢复异质双专家分治（默认关闭，即运行 Joint Agent 消融）",
    )
    parser.add_argument("--no-distiller", action="store_true", help="兼容开关：关闭残差聚类蒸馏与跨集统计信号卡")
    parser.add_argument("--no-compiler", action="store_true", help="兼容开关：关闭贪心子模组合编译，整包直接提交")
    parser.add_argument("--no-overfit-guard", action="store_true", help="兼容开关：关闭 K-fold 稳定性下界与训练集泛化门控")
    parser.add_argument("--no-multi-paradigm", action="store_true", help="兼容开关：关闭多范式合成引导，退回单点正则")
    parser.add_argument("--no-micro-repair", action="store_true", help="兼容开关：关闭高潜力微伤单函数微修")
    parser.add_argument("--sequential", action="store_true", help="仅 --with-specialists 时生效：禁用双专家并发调用")
    parser.add_argument(
        "--sync-v1-from",
        choices=("benchmark", "benchmark_rerun"),
        default=None,
        help="可选：运行前从 benchmark 或 benchmark_rerun 同步冻结起点 v1/lfs.py（仅当 versions/v2 不存在时允许）",
    )
    return parser


def run_cli(default_dataset=None, argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")

    parser = build_parser(default_dataset=default_dataset)
    args = parser.parse_args(argv)
    dataset = default_dataset or args.dataset
    folder = ROOT_DIR / dataset

    if args.sync_v1_from is not None:
        if (folder / "versions" / "v2").exists():
            raise RuntimeError(f"{dataset} 已存在 v2 及后续版本，为保护实验历史拒绝覆盖 v1/lfs.py。")
        src = ROOT_DIR.parent / args.sync_v1_from / dataset / "versions" / "v1" / "lfs.py"
        if not src.is_file():
            raise FileNotFoundError(f"未找到起点文件：{src}")
        dst = folder / "versions" / "v1" / "lfs.py"
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        print(f"已从 {args.sync_v1_from}/{dataset} 同步起点 v1/lfs.py。", flush=True)

    config = ResCoConfig(
        max_lf_changes=args.max_lf_changes,
        feedback_seed=args.seed,
        acceptance_epsilon=args.acceptance_epsilon,
        rejection_patience=args.rejection_patience,
        enable_distiller=not args.no_distiller,
        enable_specialists=args.with_specialists,
        enable_compiler=not args.no_compiler,
        enable_overfit_guard=not args.no_overfit_guard,
        enable_multi_paradigm=not args.no_multi_paradigm,
        enable_micro_repair=not args.no_micro_repair,
        parallel_specialists=not args.sequential,
    )
    run_iterations(folder, args.version, args.iterations, config=config)


if __name__ == "__main__":
    try:
        run_cli()
    except (EOFError, KeyboardInterrupt):
        print("\n已停止。", file=sys.stderr)
        raise SystemExit(1)
    except Exception as error:
        print(f"\n停止：{error}", file=sys.stderr)
        raise SystemExit(1)
