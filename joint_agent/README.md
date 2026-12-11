# Joint Agent（单联合智能体，合并双专家为单 Agent）消融实验框架

本目录参照 `benchmark/` 搭建，用于执行论文 **4.4 节** 的严格单变量消融实验：**将双智能体（`CoverageSynthesizer ∥ PrecisionSurgeon`）合并为单个联合智能体（`JointAgent`）**，覆盖全部 8 个任务：`AGnews`、`CHECKED`、`EDOS`、`IMDb`、`SMS`、`Yelp`、`YouTube`、`Youtube_Collusion_Scam`。

## 与完整方法（`benchmark/`）的严格控制变量对照

| 环节 | 完整方法（`benchmark/`） | 本消融（`joint_agent/`） |
| :--- | :--- | :--- |
| **残差证据蒸馏器（4.3 节）** | 开启（残差聚类 + 跨集信号卡 + 过拟合警示词 + 文体结构 + 留一法外科分诊） | **完全一致**（`core/distiller.py` 逐字相同） |
| **规则生成与修正智能体（4.4 节）** | 两个隔离并行的专职智能体：`CoverageSynthesizer`（只看 $\mathcal{F}_{\mathrm{gen}}$ 输出 `add`）∥ `PrecisionSurgeon`（按需只看 $\mathcal{F}_{\mathrm{ref}}$ 输出 `modify`/`delete`） | **合并为单个 `JointAgent`**：单次 LLM 调用同时接收 `residual_evidence`（$\mathcal{F}_{\mathrm{gen}}$）与 `problematic_lfs`（$\mathcal{F}_{\mathrm{ref}}$），一次生成 `add` / `modify` / `delete` 混合候选池 |
| **提示词范式引导与约束** | 多范式指南（`pattern` / `lexicon_balance` / `structural`）+ 长文本/中文提示 + `delete_delta_q` 指导 + 严禁过拟合 + AST 安全规则 | **完全一致**（完整继承双专家的全部指南与约束，消除提示词细节混杂） |
| **候选池容量与动作空间** | Agent A 至多 $B$ 条 `add` + Agent B 对每条问题 LF 至多 2 条 `modify`/`delete` | **完全对齐**（`add` 上限 $B$，且仅允许针对 `problematic_lfs` 输出 `modify`/`delete`，上限 $2\cdot|\Lambda_{\mathrm{bad}}|$） |
| **AST 校验、过拟合门控与稳定性评分（4.5.1–4.5.2 节）** | 开启（`core/ast_ops.py`、`core/compiler.py`） | **完全一致**（逐字相同） |
| **集合级动态贪心选择与反向剪枝（4.5.3 节）** | 开启（$\Delta S(o\mid\Lambda_{\mathrm{cur}})$ + 留一法反向剪枝，预算 $B=5$） | **完全一致**（逐字相同） |
| **按需单函数微修（4.5.4 节）** | 开启（`MicroRepair`） | **完全一致**（逐字相同） |
| **聚合评估与外层验收（4.6 节）** | Snorkel + `simple_vote`，$\Delta Q > 0.01$ | **完全一致** |
| **数据与起点** | 共享 `data/<task>/` 冻结划分，冻结 `versions/v1/lfs.py` | **完全一致**（隔离输出，不污染 `benchmark/`） |

## 运行方式（使用 `D:\Miniconda\python.exe`）

```powershell
# 1. 运行单个任务的 Joint Agent 消融迭代（默认 4 轮，enable_specialists=False）
D:\Miniconda\python.exe D:\ResCo_LF\joint_agent\run.py --dataset SMS --iterations 4
D:\Miniconda\python.exe D:\ResCo_LF\joint_agent\run.py --dataset YouTube --iterations 4
D:\Miniconda\python.exe D:\ResCo_LF\joint_agent\run.py --dataset IMDb --iterations 4
D:\Miniconda\python.exe D:\ResCo_LF\joint_agent\run.py --dataset Yelp --iterations 4
D:\Miniconda\python.exe D:\ResCo_LF\joint_agent\run.py --dataset AGnews --iterations 4
D:\Miniconda\python.exe D:\ResCo_LF\joint_agent\run.py --dataset EDOS --iterations 4
D:\Miniconda\python.exe D:\ResCo_LF\joint_agent\run.py --dataset Youtube_Collusion_Scam --iterations 4
D:\Miniconda\python.exe D:\ResCo_LF\joint_agent\run.py --dataset CHECKED --iterations 4

# 也支持进入各任务直接调用 orchestrator.py（与 benchmark 同口径）
D:\Miniconda\python.exe D:\ResCo_LF\joint_agent\SMS\orchestrator.py --iterations 4

# 2. 训练下游 TF-IDF + 逻辑回归（以及按需训练 BERT）
D:\Miniconda\python.exe D:\ResCo_LF\joint_agent\SMS\tools\train_logistic.py
D:\Miniconda\python.exe D:\ResCo_LF\joint_agent\YouTube\tools\train_logistic.py
D:\Miniconda\python.exe D:\ResCo_LF\joint_agent\IMDb\tools\train_logistic.py
D:\Miniconda\python.exe D:\ResCo_LF\joint_agent\Yelp\tools\train_logistic.py
D:\Miniconda\python.exe D:\ResCo_LF\joint_agent\AGnews\tools\train_logistic.py
D:\Miniconda\python.exe D:\ResCo_LF\joint_agent\EDOS\tools\train_logistic.py
D:\Miniconda\python.exe D:\ResCo_LF\joint_agent\Youtube_Collusion_Scam\tools\train_logistic.py

# 3. 自动汇总并与 benchmark（前 4 轮同预算）对比
D:\Miniconda\python.exe D:\ResCo_LF\joint_agent\summarize_ablation.py
```

## 产物说明

- 各任务迭代记录保存在 `joint_agent/<task>/versions/v1..vN/`、`iterations.csv`、`tokens.csv`、`timing.csv`、`report.md`
- 每轮原始联合调用与候选池审计保存在 `versions/vK/results/joint_agent_raw.txt`、`specialist_candidates.json`（含 `"mode": "joint_agent"`）、`compile_report.json` 与 `decision.json`（含 `"method": "ResCo-LF (Joint Agent)"` 与 `"enable_specialists": false`）
- 全局对比汇总保存在 `joint_agent/ablation_summary.md` 与 `joint_agent/ablation_summary.json`
