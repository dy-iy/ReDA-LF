# w/o Residual Guidance（移除残差引导）消融实验框架

本目录参照 `benchmark/` 搭建，用于执行论文 **4.3.2 节** 的严格单变量消融实验：**`w/o Residual Guidance`（移除残差引导）**，覆盖全部 8 个任务：`AGnews`、`CHECKED`、`EDOS`、`IMDb`、`SMS`、`Yelp`、`YouTube`、`Youtube_Collusion_Scam`。

## 与完整方法（`benchmark/`）的严格控制变量对照

| 环节 | 完整方法（`benchmark/`） | 本消融（`no_residual/`） |
| :--- | :--- | :--- |
| **开发集抽样池** | 仅提取当前聚合弃权残差（`valid_abstain_mask`） | **完整开发集**（取消残差过滤） |
| **训练集抽样池** | 仅提取当前全弃权未覆盖残差（`train_uncovered_mask`） | **完整未标注训练集**（取消残差过滤） |
| **选样方式** | 按类别 TF-IDF + MiniBatchKMeans 聚类选中心代表 | **按类别随机抽取开发集样例、随机抽取训练集样例** |
| **残差词项评分** | 跨集泛化统计信号卡（Wilson 下界 + train 频次）与过拟合警示词 | **移除**（`generalizable_signal_cards={}`、`overfit_warning_terms={}`） |
| **样本数量预算** | 二分类 valid 9条/类（共18条），多分类 4条/类（共16条）；train 4条 | **完全一致**（二分类 9条/类、多分类 4条/类、train 4条） |
| **输入长度预算** | 长文本 `max_chars=420`、短文本 `max_chars=340` | **完全一致**（同 `max_chars` 截断压缩，无残差锚词） |
| **其余组件** | 已有 LF 摘要、修正智能体（Agent B）、抗过拟合实证子集编译器、MicroRepair、验收门槛 | **完全一致** |
| **数据与起点** | 共享 `data/<task>/` 冻结划分，冻结 `versions/v1/lfs.py` | **完全一致**（隔离输出，不污染 `benchmark/`） |

## 运行方式（在 `d:\ResCo_LF\no_residual` 目录下执行）

```powershell
# 1. 运行单个任务的 w/o Residual Guidance 消融迭代（默认关闭残差引导）
python run.py --dataset AGnews --iterations 4
python run.py --dataset CHECKED --iterations 4
python run.py --dataset EDOS --iterations 4
python run.py --dataset IMDb --iterations 4
python run.py --dataset SMS --iterations 4
python run.py --dataset Yelp --iterations 4
python run.py --dataset YouTube --iterations 4
python run.py --dataset Youtube_Collusion_Scam --iterations 4

# 也支持进入各任务直接调用 orchestrator.py（与 benchmark 同口径）
python SMS/orchestrator.py --iterations 4

# 2. 训练下游 TF-IDF + 逻辑回归（以及按需训练 BERT）
python AGnews/tools/train_logistic.py
python CHECKED/tools/train_logistic.py
python EDOS/tools/train_logistic.py
python IMDb/tools/train_logistic.py
python SMS/tools/train_logistic.py
python Yelp/tools/train_logistic.py
python YouTube/tools/train_logistic.py
python Youtube_Collusion_Scam/tools/train_logistic.py

# 3. 汇总对比 benchmark（完整方法）与 no_residual（消融），输出 4 项重点指标：
#    LF 覆盖率及每轮新增覆盖量 / 少数类召回率 / 下游 Macro-F1 / 每万 Token 净收益提升
python summarize_ablation.py
```

## 产物说明

- 各任务迭代记录保存在 `no_residual/<task>/versions/v1..vN/`、`iterations.csv`、`tokens.csv`、`timing.csv`、`report.md`
- 每轮蒸馏诊断审计保存在 `versions/vK/results/distilled_evidence.json`（含 `residual_guidance_enabled: false`、`sampling_mode: "random_full_dataset_by_class"`、`sample_budget`）
- 全局对比汇总保存在 `no_residual/ablation_summary.md` 与 `no_residual/ablation_summary.json`
