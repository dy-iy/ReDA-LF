"""在目标域上用迁移生成的弱标签微调 bert-base-cased（复用 benchmark 同口径训练器）。"""

from pathlib import Path
import sys
from types import ModuleType

sys.dont_write_bytecode = True

TOOLS_DIR = Path(__file__).resolve().parent
TRANSFER_DIR = TOOLS_DIR.parent
REPO_ROOT = TRANSFER_DIR.parent

if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from task import DATASET


def load_benchmark_bert_module():
    """以当前迁移目录作为 TASK_DIR 动态加载 benchmark/<target>/tools/train_bert.py。"""
    source_path = REPO_ROOT / "benchmark" / DATASET / "tools" / "train_bert.py"
    if not source_path.is_file():
        raise FileNotFoundError(f"找不到基准 BERT 训练脚本：{source_path}")
    module = ModuleType("transfer_train_bert")
    # 关键：将 __file__ 绑定到当前迁移目录，使 TASK_DIR 与输出目录全部落在当前迁移文件夹内。
    module.__file__ = str(Path(__file__).resolve())
    module.__package__ = ""
    code = compile(source_path.read_text(encoding="utf-8-sig"), str(source_path), "exec")
    exec(code, module.__dict__)
    return module


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    module = load_benchmark_bert_module()
    module.main(argv=argv)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterrupted.", file=sys.stderr)
        sys.exit(130)
