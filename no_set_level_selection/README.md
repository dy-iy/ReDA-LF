# w/o Set-Level Selection（移除集合级组合优化）消融实验框架

本目录参照 `benchmark/` 搭建，用于执行论文 **4.5.3 节** 的严格单变量消融实验：**`w/o Set-Level Selection`（移除集合级组合优化）**，覆盖全部 8 个任务：`AGnews`、`CHECKED`、`EDOS`、`IMDb`、`SMS`、`Yelp`、`YouTube`、`Youtube_Collusion_Scam`。

## 与完整方法（`benchmark/`）的严格控制变量对照

| 环节 | 完整方法（`benchmark/`） | 本消融（`no_set_level_selection/`） |
| :--- | :--- | :--- |
| **残差证据蒸馏器（4.3 节）** | 开启（残差聚类 + 跨集信号卡 + 外科分诊） | **完全一致** |
| **双专家并行生成与修正（4.4 节）** | 开启（`CoverageSynthesizer ∥ PrecisionSurgeon`） | **完全一致** |
| **AST 校验、过拟合门控与稳定性评分（4.5.1–4.5.2 节）** | 开启（$S(\Lambda)=Q(\Lambda)-\beta\sigma_F(\Lambda)-\gamma\operatorname{Conflict}(\Lambda,\mathcal{D}_u)$ + 训练集泛化门控） | **完全一致** |
| **组合选择（4.5.3 节）** | 动态边际收益前向贪心 $\Delta S(o\mid\Lambda_{\text{cur}})$ + 留一法反向剪枝（LOO Pruning） | **移除**：仅一次性独立计算 $\Delta S_i = S(\Lambda^{(t)}\oplus o_i)-S(\Lambda^{(t)})$，按独立收益固定排序取至多 $B=5$ 项满足单项约束且目标不冲突的候选，**直接合并、不剪枝** |
| **按需单函数微修（4.5.4 节）** | 开启（`MicroRepair`） | **完全一致** |
| **聚合评估与外层验收（4.6 节）** | Snorkel + `simple_vote`，$\Delta Q > 0.01$ | **完全一致** |

## 运行命令（使用 `D:\Miniconda\python.exe`）

```powershell
# 1. 迭代 4 轮（7 个主论文数据集 + 可选 CHECKED）
D:\Miniconda\python.exe D:\ResCo_LF\no_set_level_selection\run.py --dataset SMS --iterations 4
D:\Miniconda\python.exe D:\ResCo_LF\no_set_level_selection\run.py --dataset YouTube --iterations 4
D:\Miniconda\python.exe D:\ResCo_LF\no_set_level_selection\run.py --dataset IMDb --iterations 4
D:\Miniconda\python.exe D:\ResCo_LF\no_set_level_selection\run.py --dataset Yelp --iterations 4
D:\Miniconda\python.exe D:\ResCo_LF\no_set_level_selection\run.py --dataset AGnews --iterations 4
D:\Miniconda\python.exe D:\ResCo_LF\no_set_level_selection\run.py --dataset EDOS --iterations 4
D:\Miniconda\python.exe D:\ResCo_LF\no_set_level_selection\run.py --dataset Youtube_Collusion_Scam --iterations 4
D:\Miniconda\python.exe D:\ResCo_LF\no_set_level_selection\run.py --dataset CHECKED --iterations 4

# 2. 下游 TF-IDF + 逻辑回归
D:\Miniconda\python.exe D:\ResCo_LF\no_set_level_selection\SMS\tools\train_logistic.py
D:\Miniconda\python.exe D:\ResCo_LF\no_set_level_selection\YouTube\tools\train_logistic.py
D:\Miniconda\python.exe D:\ResCo_LF\no_set_level_selection\IMDb\tools\train_logistic.py
D:\Miniconda\python.exe D:\ResCo_LF\no_set_level_selection\Yelp\tools\train_logistic.py
D:\Miniconda\python.exe D:\ResCo_LF\no_set_level_selection\AGnews\tools\train_logistic.py
D:\Miniconda\python.exe D:\ResCo_LF\no_set_level_selection\EDOS\tools\train_logistic.py
D:\Miniconda\python.exe D:\ResCo_LF\no_set_level_selection\Youtube_Collusion_Scam\tools\train_logistic.py

# 3. 自动汇总与 benchmark 对比
D:\Miniconda\python.exe D:\ResCo_LF\no_set_level_selection\summarize_ablation.py
```
