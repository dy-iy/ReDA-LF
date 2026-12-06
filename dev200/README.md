# dev200 低开发集鲁棒性实验框架（开发集 = 200 条）

本目录参照 `benchmark/` 搭建，用于评估 ResCo-LF 在带标签开发集严格限制为 **200 条** 时的规则迭代与下游分类稳定性，覆盖 5 个任务：`SMS`、`Yelp`、`AGnews`、`IMDb`、`Youtube_Collusion_Scam`。

## 数据隔离与抽样说明

- **嵌套分层抽样（`seed=42`）**：`dev50 ⊂ dev100 ⊂ dev200 ⊂ data/<task>/valid`，保留原类别比例与原始行顺序，且每个类别样本数均满足 5 折分层稳定性评分要求（$\ge 5$）。
- **完全独立于主实验**：本目录 `core/dataset_paths.py` 默认锁定读取 `dev200/data/`；`train.csv` 与 `test.csv` 与原冻结划分完全一致（SHA-256 严格校验），不会污染 `benchmark/`。
- **起点一致**：各任务 `versions/v1/lfs.py` 均从 `benchmark/<task>/versions/v1/lfs.py` 复制冻结。

## 运行命令（在 `d:\ResCo_LF\dev200` 目录下执行）

```powershell
# 1. 离线校验 5 个任务的小开发集冻结数据（可选）
python SMS/tools/data.py
python Yelp/tools/data.py
python AGnews/tools/data.py
python IMDb/tools/data.py
python Youtube_Collusion_Scam/tools/data.py

# 2. 运行 ResCo-LF 规则迭代（与 benchmark/run.py 用法完全一致）
python run.py --dataset SMS --iterations 4
python run.py --dataset Yelp --iterations 4
python run.py --dataset AGnews --iterations 4
python run.py --dataset IMDb --iterations 4
python run.py --dataset Youtube_Collusion_Scam --iterations 4

# 3. 训练各任务下游 TF-IDF + 逻辑回归
python SMS/tools/train_logistic.py
python Yelp/tools/train_logistic.py
python AGnews/tools/train_logistic.py
python IMDb/tools/train_logistic.py
python Youtube_Collusion_Scam/tools/train_logistic.py

# 4. 自动汇总并与 benchmark（完整开发集）对比生成 dev_summary.md
python summarize_dev.py
```
