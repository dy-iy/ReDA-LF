# 3 Preliminaries

**程序化弱监督与投票矩阵。**设未标注训练集为 $\mathcal{D}_u = \{x_i\}_{i=1}^{N}$，小规模带标签开发集为 $\mathcal{D}_v = \{(x_i, y_i)\}_{i=1}^{M}$（$M \ll N$，$x_i \in \mathcal{X}$，$y_i \in \mathcal{Y} = \{0, 1, \ldots, K-1\}$），独立测试集为 $\mathcal{D}_{te}$。$\mathcal{D}_u$ 的真实标签全程不可见，$\mathcal{D}_{te}$ 仅用于最终评测。

一条**标注函数（Labeling Function, LF）** $\lambda : \mathcal{X} \to \mathcal{Y} \cup \{-1\}$ 为可执行规则（如关键词模式、打分逻辑或结构判断），对输入文本输出类别或弃权值 $-1$。将 LF 集合 $\Lambda = \{\lambda_1, \ldots, \lambda_m\}$ 应用于数据集 $\mathcal{D}$ 得到投票矩阵 $L_{\mathcal{D}}(\Lambda)$，其中 $L_{\mathcal{D}}(\Lambda)[i, j] = \lambda_j(x_i)$。样本至少收到一张非弃权票即被*覆盖*，有效投票指向不同类别则形成*冲突*。数据集 $\mathcal{D}$ 上的**投票冲突率（Voting Conflict Rate）** 定义为：

$$
\operatorname{Conflict}(\Lambda, \mathcal{D}) = \frac{1}{|\mathcal{D}|} \sum_{i=1}^{|\mathcal{D}|} \mathbf{1}\!\left[\left|\{L_{\mathcal{D}}(\Lambda)[i, j] \mid L_{\mathcal{D}}(\Lambda)[i, j] \neq -1\}\right| > 1\right]. \tag{1}
$$

聚合器将 $L_{\mathcal{D}}(\Lambda)$ 的每一行汇总为弱标签 $\hat{y}_i(\Lambda) \in \mathcal{Y} \cup \{-1\}$。简单多数投票忽略弃权项并输出唯一最高票类别（全弃权或平票时弃权），Snorkel 等标签模型则依据投票模式估计各 LF 的可靠性。一条 LF 对最终标签的作用取决于其与其他 LF 的交互：以二分类为例，投票向量 $(1, 0, -1)$ 与 $(1, 1, 0)$ 均被覆盖且存在冲突，但多数投票在前者因平票而弃权，在后者则输出类别 $1$。最终，未标注集上的非弃权弱标签用于训练下游分类器并在 $\mathcal{D}_{te}$ 上评测。

**问题定义。**给定初始 LF 集合 $\Lambda^{(0)}$、$\mathcal{D}_u$ 与 $\mathcal{D}_v$，我们的目标是在单轮编辑预算 $B$ 限制下迭代优化 $\Lambda^{(t)}$，提升弱标签质量与下游分类性能。每轮更新不重写整份脚本，而是表示为编辑操作 $o = (a_o, n_o, f_o)$，其中 $a_o \in \{\mathrm{add}, \mathrm{modify}, \mathrm{delete}\}$ 为编辑类型，$n_o$ 为目标 LF 名称，$f_o$ 为可执行 Python 代码（删除时 $f_o = \varnothing$）；记 $\Lambda \oplus \mathcal{O}$ 为对 $\Lambda$ 应用目标互异的编辑子集 $\mathcal{O}$（$|\mathcal{O}| \le B$）后的新集合。

在 $\mathcal{D}_v$ 上，本文以简单多数投票下的**类别均衡净标注收益（Class-Balanced Net Labeling Utility）** 评估 LF 集合：

$$
Q(\Lambda) = \frac{1}{K} \sum_{k=0}^{K-1} u_k(\Lambda), \qquad
u_k(\Lambda) = \frac{C_k(\Lambda) - \alpha W_k(\Lambda)}{M_k}, \tag{2}
$$

其中 $C_k(\Lambda), W_k(\Lambda), A_k(\Lambda)$ 分别为真实类别 $k$ 预测正确、错误与弃权的样本数（$M_k = C_k + W_k + A_k$），默认 $\alpha = 1$。单类净标注收益 $u_k(\Lambda) \in [-\alpha, 1]$ 对正确投票记 $+1$、弃权记 $0$、误标罚 $-\alpha$，各类等权平均避免多数类主导优化方向。另记单类召回率为 $R_k(\Lambda) = C_k(\Lambda) / M_k$。

---

# 4 Methodology

**方法概览。** 我们提出 **ResCo-LF**，依据候选编辑对整组投票结果的边际收益迭代优化 LF 集合。图 1 展示了单轮流程（完整过程见 Algorithm 1），包含三个步骤：

1. *残差与错误诊断（§4.1）*：基于 $\mathcal{D}_v$ 与 $\mathcal{D}_u$ 上的当前投票结果，分别构造面向**覆盖缺口**的反馈 $\mathcal{F}_{\mathrm{gen}}$ 与面向问题 LF 的反馈 $\mathcal{F}_{\mathrm{ref}}$。
2. *并行规则生成与修正（§4.2）*：生成智能体与修正智能体分别基于 $\mathcal{F}_{\mathrm{gen}}$ 和 $\mathcal{F}_{\mathrm{ref}}$ 并行运行，直接输出可执行编辑并汇入候选池 $\mathcal{P}$。
3. *集合级选择与更新验收（§4.3）*：过滤候选后，通过贪心选择与反向剪枝选出至多 $B$ 项编辑，仅当开发集净标注收益 $Q$ 明显提升时接受更新。

为简洁起见，单轮 $t$ 内不致歧义时省略上标 $(t)$。

![ResCo-LF 框架概览](图片和附件/image.png)

### Algorithm 1：ResCo-LF

<img src="图片和附件/algorithm1_zh.png" alt="Algorithm 1：ResCo-LF 迭代优化流程" style="zoom: 33%;" />

## 4.1 残差与错误诊断

直接将长文本与全部已有 LF 代码输入 LLM 成本高、易分散注意力，且在类别不平衡时容易忽视少数类。调用模型前，ResCo-LF 先基于 $\mathcal{D}_v$ 与 $\mathcal{D}_u$ 上的投票结果构建两份精简反馈。

**覆盖缺口反馈（$\mathcal{F}_{\mathrm{gen}}$）。** $\mathcal{F}_{\mathrm{gen}}$ 不包含已有 LF 源码，仅提供四类精简信息：

- *优先类别与 LF 摘要*：按单类净标注收益 $u_k$ 升序排列所有类别（平手按召回率 $R_k$ 升序），将 $u_k < \tau_u$ 的类别纳入优先集合 $\mathcal{Y}_{\mathrm{pri}}$（全达标时取最末位），附带各类 $(C_k, W_k, A_k)$ 统计及已有 LF 的简要指标清单，避免生成重复规则。
- *按类分层残差聚类*：为解决真正的覆盖缺口，分别提取开发集各类弃权**残差样本**（含全弃权与平票）及未标注集中尚未触发任何 LF 的残差样本：

  $$
  \mathcal{R}_k = \{i \mid (x_i, y_i) \in \mathcal{D}_v,\; y_i = k,\; \hat{y}_i = -1\}, \qquad
  \mathcal{U} = \{i \mid x_i \in \mathcal{D}_u,\; \forall j,\; L_{\mathcal{D}_u}[i, j] = -1\}. \tag{3}
  $$

  对每个 $\mathcal{R}_k$ 与 $\mathcal{U}$ 分别执行 TF-IDF 向量化与 $k$-means 聚类，选取最接近簇中心的代表样例及高权重词项。按类抽样保证少数类残差样本得到呈现，聚类则揭示同一类别内的不同表达模式。

- *跨集合判别词项*：对候选词项 $w$ 与类别 $k$，按**文档频次**（包含词项 $w$ 的样本数）记其在 $\mathcal{D}_v$ 中的频次为 $n_v(w)$、类别 $k$ 频次为 $s_{v,k}(w)$、类 $k$ 残差样本中的频次为 $m_{v,k}(w)$、未标注残差样本 $\mathcal{U}$ 中的频次为 $n_u(w)$。我们使用经验精确率 $s_{v,k}(w) / n_v(w)$ 的 **Wilson 下界** $p_{\mathrm{lb},k}(w)$（置信参数见附录 A.1）抑制低频波动，并按以下得分对筛选后的词项排序：

  $$
  g_k(w) = p_{\mathrm{lb},k}(w)\, \log\!\bigl(1 + m_{v,k}(w)\bigr)\, \log\!\bigl(1 + n_u(w)\bigr). \tag{4}
  $$

  该得分同时兼顾类别精确率置信度、当前开发集覆盖缺口以及未标注残差样本中的出现频次。

  对于在 $\mathcal{D}_v$ 上精确率高但在 $\mathcal{D}_u$ 中极少出现的词项，系统单独标记为*慎用词提示*，以减少对开发集专有词的过拟合。

- *文本结构统计*：汇总未覆盖样本的长度、标点、链接与多行比例，为非关键词 LF 提供线索。

**问题 LF 反馈（$\mathcal{F}_{\mathrm{ref}}$）。** 多条 LF 共同投票时，单条 LF 的独立误标未必降低最终弱标签质量。为此，我们通过**逐条移除分析（Leave-One-Rule-Out Analysis）** 度量单条 LF 对当前集合的实际影响——从开发集投票矩阵中移除 $\lambda_j$ 对应列并重新聚合，计算其净标注收益变化：

$$
d_j = Q(\Lambda \setminus \{\lambda_j\}) - Q(\Lambda). \tag{5}
$$

当 $d_j > 0$ 时，删除 $\lambda_j$ 可直接提升整体净标注收益。综合 $d_j$、开发集误标数、单条准确率与未标注集投票冲突率，按风险排序筛出少量待修 LF 子集 $\Lambda_{\mathrm{bad}} \subseteq \Lambda$（详见附录 A.1）。$\mathcal{F}_{\mathrm{ref}}$ 仅提供 $\Lambda_{\mathrm{bad}}$ 中各 LF 的源码、单条指标及对应的开发集误标与未标注冲突样例；当 $\Lambda_{\mathrm{bad}} = \emptyset$ 时，本轮不调用修正智能体。图 2 展示了 YouTube（$v_2$）上实际提取的两路诊断反馈 $(\mathcal{F}_{\mathrm{gen}}, \mathcal{F}_{\mathrm{ref}})$。

![图 2：YouTube（v2）上的两路精简反馈示例](图片和附件/fig_dual_feedback_card.png)

## 4.2 并行规则生成与修正

ResCo-LF 将新规则生成与旧规则修正拆分为两个并行 LLM 智能体，分别读取 $\mathcal{F}_{\mathrm{gen}}$ 与 $\mathcal{F}_{\mathrm{ref}}$ 并直接输出可执行的 Python 编辑操作：

- **生成智能体（$\mathcal{F}_{\mathrm{gen}} \mapsto \mathcal{P}_{\mathrm{gen}}$）** 围绕 $\mathcal{Y}_{\mathrm{pri}}$、残差样本簇、高分词项及结构统计，提议多条互补的纯 Python 新增 LF（`add`，涵盖关键词/正则、加权打分或结构语境判断），同时对照 LF 摘要避免重复并避开慎用词提示。
- **修正智能体（$\mathcal{F}_{\mathrm{ref}} \mapsto \mathcal{P}_{\mathrm{ref}}$）** 在 $\Lambda_{\mathrm{bad}} \neq \emptyset$ 时并发运行，结合待修 LF 源码、逐条移除收益变化 $d_j$ 与错例/冲突样例，提议**修改（`modify`）**（如收紧触发边界、补充否定/转折排除或辅助条件）或**删除（`delete`）**（针对 $d_j > 0$ 且难以局部收紧的 LF），并要求修改面向同类错例泛化。

两路输出采用统一格式 $o = (a_o, n_o, f_o)$，合并为候选池 $\mathcal{P} = \mathcal{P}_{\mathrm{gen}} \cup \mathcal{P}_{\mathrm{ref}}$。承接图 2 中的同一轮 YouTube 实例，图 3 展示了 `GenAgent` 新增 LF 覆盖弃权样本、`RefAgent` 修改 $\lambda_{\mathrm{op}}$ 同时消除开发集误标与未标注平票冲突的效果。

![图 3：YouTube（v2 到 v3）候选编辑与投票变化示例](图片和附件/fig_running_example.png)

## 4.3 集合级选择与更新验收

**合法性校验与未标注覆盖过滤。** 候选 $o \in \mathcal{P}$ 先经语法与接口校验，并在 $\mathcal{D}_v, \mathcal{D}_u$ 上试跑以确认输出属于 $\mathcal{Y} \cup \{-1\}$。通过校验的投票列会被缓存，评估不同编辑组合时仅需对投票矩阵增删或替换列。对 `add` 候选，进一步剔除双集零命中或相对 $\mathcal{D}_v$ 在 $\mathcal{D}_u$ 上覆盖严重不足的候选（阈值见附录 A.3），余下候选构成 $\mathcal{P}_{\mathrm{valid}}$。

**集合级选择评分。** 仅最大化小开发集上的 $Q(\Lambda)$ 易选出依赖少数样本的脆弱编辑，或推高未标注集的投票冲突率。为此，我们采用**分层子集稳定性评价（Stratified Subset Stability Evaluation）**：并非执行传统交叉验证，而是将 $\mathcal{D}_v$ 按类别分层划分为 $F$ 个互斥子集 $\{\mathcal{D}_{v,f}\}_{f=1}^{F}$，以同一组聚合预测在不同子集上的净标注收益波动作为选择正则项：

$$
Q_f(\Lambda) = \frac{1}{K} \sum_{k=0}^{K-1} \frac{C_{k,f}(\Lambda) - \alpha W_{k,f}(\Lambda)}{M_{k,f}}, \qquad
\sigma_F(\Lambda) = \sqrt{\frac{1}{F} \sum_{f=1}^{F} \bigl(Q_f(\Lambda) - \bar{Q}_F(\Lambda)\bigr)^2}, \tag{6}
$$

其中 $\bar{Q}_F(\Lambda) = \frac{1}{F}\sum_{f=1}^{F} Q_f(\Lambda)$。候选集合的**集合级选择（Set-level Selection）** 评分定义为：

$$
S(\Lambda) = Q(\Lambda) - \beta\,\sigma_F(\Lambda) - \gamma\,\operatorname{Conflict}(\Lambda, \mathcal{D}_u), \tag{7}
$$

其中 $\beta, \gamma \ge 0$ 分别控制开发集子集间波动与未标注集投票冲突率的惩罚权重。

**贪心选择与反向剪枝。** 多条 LF 在投票聚合中相互影响，单独有效的编辑加入集合后可能引入冲突。从 $\Lambda_{\mathrm{cur}} = \Lambda^{(t)}$ 与 $\mathcal{O} = \emptyset$ 出发，我们在预算 $B$ 内（每个目标 LF 至多一项编辑）分两步搜索：

- *前向贪心选择*：每步重新计算其余候选相对于当前集合 $\Lambda_{\mathrm{cur}}$ 的边际收益：

  $$
  \Delta S(o \mid \Lambda_{\mathrm{cur}}) = S(\Lambda_{\mathrm{cur}} \oplus o) - S(\Lambda_{\mathrm{cur}}), \qquad
  \Delta Q(o \mid \Lambda_{\mathrm{cur}}) = Q(\Lambda_{\mathrm{cur}} \oplus o) - Q(\Lambda_{\mathrm{cur}}). \tag{8}
  $$

  选入满足 $\Delta S > 0$ 且 $\Delta Q \ge 0$ 的最大 $\Delta S$ 候选并更新 $\Lambda_{\mathrm{cur}} \leftarrow \Lambda_{\mathrm{cur}} \oplus o^*$，直至达到预算 $B$ 或无可行候选。每步重算可即时反映已选编辑带来的覆盖重叠与平票。

- *反向剪枝*：当 $|\mathcal{O}| > 1$ 时，逐一尝试撤回 $\mathcal{O}$ 中的编辑；若撤回后 $Q$ 不降且 $S$ 在数值容差内保持或提高，则移除该编辑，重复直至无法继续剪枝。最少 LF 数限制、空选回退及低增益单函数微修等细节见附录 A.4。

图 4 承接同一轮 YouTube（$v_2 \to v_3$）案例，展示逐步重算 $\Delta S$ 如何折减重叠候选（$+a_3$）、拦截对同一 LF 的冲突删除（$-d_1$），并跳过单条准确率 100% 但对集合无增量的冗余候选（$+a_4$）。

![图 4：YouTube（v2 到 v3）贪心选择与边际收益重算过程](图片和附件/fig_greedy_selection.png)

**更新验收。** 应用 $\mathcal{O}^{(t)}$ 得到候选集合 $\widetilde{\Lambda}^{(t+1)} = \Lambda^{(t)} \oplus \mathcal{O}^{(t)}$，仅当完整开发集净标注收益至少提升 $\epsilon > 0$ 时才替换当前集合：

$$
A^{(t)} = \mathbf{1}\!\left[Q\bigl(\widetilde{\Lambda}^{(t+1)}\bigr) > Q\bigl(\Lambda^{(t)}\bigr) + \epsilon\right]. \tag{9}
$$

若 $A^{(t)} = 1$，则更新 $\Lambda^{(t+1)} = \widetilde{\Lambda}^{(t+1)}$ 并重置连续拒绝计数；否则保留 $\Lambda^{(t)}$ 并向下一轮传递简要拒绝信息。被接受版本的开发集 $Q$ 值单调不降；当连续 $P$ 个有效候选被拒或达到 $T_{\max}$ 轮时停止迭代。

**弱标签构建。** 迭代结束后，冻结 $\Lambda^* = \Lambda^{(T)}$ 并作用于 $\mathcal{D}_u$，经聚合器 $a \in \{\text{Snorkel}, \text{simple\_vote}\}$ 过滤弃权样本，生成弱标注训练集：

$$
\widetilde{\mathcal{D}}_{u,a}^{*} = \left\{(x_i, \hat{y}_{i,a}^{*}) \mid x_i \in \mathcal{D}_u,\; \hat{y}_{i,a}^{*} \neq -1\right\}, \tag{10}
$$

用于训练下游分类模型并在 $\mathcal{D}_{te}$ 上评测（第 5 节）。

---

# Appendix A：实现细节与默认超参数

完整代码与其余工程辅助常量见公开代码库，此处列出影响方法复现的关键实现细节与默认超参数。

## A.1 诊断反馈构造

- **覆盖指标与 LF 摘要**：数据集级 LF 覆盖率与输出覆盖率为 $C_{\mathrm{LF}}(\Lambda, \mathcal{D}) = \frac{1}{|\mathcal{D}|}\sum_i \mathbf{1}[\exists j,\, L_{\mathcal{D}}(\Lambda)[i, j] \neq -1]$、$C_{\mathrm{out}}(\Lambda, \mathcal{D}) = \frac{1}{|\mathcal{D}|}\sum_i \mathbf{1}[\hat{y}_i(\Lambda) \neq -1]$。默认优先类别阈值 $\tau_u = 0.75$；LF 摘要记录函数名、开发集命中数及投票分布、命中准确率、训练集覆盖率与投票冲突率。
- **残差聚类与截断**：对残差样本 $\mathcal{R}_k, \mathcal{U}$ 使用 TF-IDF（中文字符 2–4 gram，英文词 1–2 gram）与 mini-batch $k$-means 聚类。二分类每类至多 3 簇×3 样例，多分类与 $\mathcal{U}$ 至多 2 簇×2 样例；残差样本较少时自适应缩减簇数，极少时整组保留为一簇。聚类与选样均在原文上完成，选样后仅对超长样例保留首尾及代表词/转折词附近的中部片段。
- **词项文档频次与 Wilson 下界**：$n_v(w), s_{v,k}(w), m_{v,k}(w), n_u(w)$ 均按**文档频次**（包含词项 $w$ 的样本数，非 Token 总频次）统计。Wilson 下界采用单侧 90% 置信水平（$z = 1.28$）：
  $$
  p_{\mathrm{lb},k}(w) = \max\!\left(0,\; \frac{\hat{p} + \frac{z^2}{2n} - z\sqrt{\frac{\hat{p}(1-\hat{p}) + \frac{z^2}{4n}}{n}}}{1 + \frac{z^2}{n}}\right), \qquad n = n_v(w),\;\hat{p} = \frac{s_{v,k}(w)}{n_v(w)}.
  $$
  满足基本开发集精确率与未标注支持度门槛的词项按 $g_k(w)$ 降序推荐；开发集精确率高但在 $\mathcal{D}_u$ 中几乎不出现的词项单独标为慎用词提示。
- **问题 LF 子集 $\Lambda_{\mathrm{bad}}$ 筛选**：对每条已有 LF 计算综合风险分——优先赋予正移除收益（$d_j > 0$）最高权重，其次考虑开发集误标数/低精确率与未标注投票冲突率；按风险分降序选取超过触发阈值的前至多 $K_{\mathrm{bad}} = 3$ 条进入 $\Lambda_{\mathrm{bad}}$，每条附带至多 4 条开发集错例与 3 条未标注冲突样例。

## A.2 规则接口与提示约束

所有新增和修改 LF 均为无外部模型依赖的纯 Python 函数 `def lf_name(text) -> int`，返回类别索引或 `-1`。生成提示支持三类常见模式——关键词与正则匹配、带转折/结尾加权的极性打分、以及结合标点/链接/交互等非词汇线索的结构判断；同时要求对照 LF 摘要避免重复并避开慎用词。修正提示要求修复边界适用于同类错例，不硬编码具体样例文本。

## A.3 校验、列缓存与未标注覆盖过滤

每项候选依次通过接口与 AST 语法检查，并在 $\mathcal{D}_v, \mathcal{D}_u$ 上试跑验证输出属 $\mathcal{Y} \cup \{-1\}$；其投票列会被缓存，使 `add`/`modify`/`delete` 可通过增量改列完成评估。对 `add` 候选，进一步剔除两集零命中、在 $\mathcal{D}_u$ 上低于随语料规模缩放的最小命中数，或相对 $\mathcal{D}_v$ 在 $\mathcal{D}_u$ 上触发率严重塌缩的过拟合规则。

## A.4 集合级选择实现细节

- **分层子集划分**：子集数自适应取 $F = \max\!\bigl(2,\, \min(F_{\max},\, \min_{k \in \mathcal{Y}} M_k)\bigr)$（默认上限 $F_{\max} = 5$，固定随机种子按类均匀分配），在 $\min_k M_k \ge 2$ 时保证每个子集对所有类别均满足 $M_{k,f} \ge 1$。
- **数值容差**：前向贪心选择要求 $\Delta S > 10^{-6}$ 且 $\Delta Q \ge -10^{-6}$；反向剪枝在撤回后满足 $S(\Lambda_{\mathrm{trial}}) \ge S(\Lambda_{\mathrm{cur}}) - 10^{-7}$ 且精确分数 $Q(\Lambda_{\mathrm{trial}}) \ge Q(\Lambda_{\mathrm{cur}})$ 时剔除该编辑。
- **删除下限与空选回退**：删除操作至少保留 $m_{\min} = 3$ 条 LF；若前向选择未选出任何编辑而 $\mathcal{P}_{\mathrm{valid}} \neq \emptyset$，则取单步 $\Delta S$ 最大者（$\Delta Q$ 破平）作为回退提案交由验收。
- **低增益单函数微修**：若首次组合的开发集净标注收益增量偏低，每轮可对至多一条兼具正确命中、新增未标注覆盖与局部误标的落选 `add`/`modify` 候选请求一次定向边界修改，并重新纳入校验与选择。

## A.5 聚合细节与默认超参数

记 $n_{ic}(\Lambda, \mathcal{D}) = \sum_{j=1}^{|\Lambda|}\mathbf{1}[L_{\mathcal{D}}(\Lambda)[i, j] = c]$、$s_i(\Lambda, \mathcal{D}) = \sum_{c \in \mathcal{Y}} n_{ic}(\Lambda, \mathcal{D})$。简单多数投票在 $s_i > 0$ 时以 $n_{ic}/s_i$ 计分，零票或平票输出 $-1$；Snorkel 在 $L_{\mathcal{D}_u}(\Lambda)$ 上结合开发集先验 $\pi_c = \frac{1}{M}\sum_{(x, y) \in \mathcal{D}_v}\mathbf{1}[y = c]$ 拟合标签模型。下游 TF-IDF + 逻辑回归与 BERT 模型在 $\widetilde{\mathcal{D}}_{u,a}^{*}$ 上训练（仅用 $\mathcal{D}_v$ 选超参或检查点），并在 $\mathcal{D}_{te}$ 上报告 Accuracy 与 Macro-F1（第 5 节）。

| 符号 | 含义 | 默认值 |
| :---: | :--- | :---: |
| $B$ | 单轮最大编辑数 | $5$ |
| $\alpha$ | $Q(\Lambda)$ 误标惩罚系数 | $1$ |
| $\tau_u$ | 优先类别净标注收益阈值 | $0.75$ |
| $z$ | Wilson 下界置信参数（单侧 90%） | $1.28$ |
| $K_{\mathrm{bad}}$ | 每轮待修规则子集 $\Lambda_{\mathrm{bad}}$ 上限 | $3$ |
| $F_{\max}$ | 分层开发集子集数上限 | $5$ |
| $\beta$ | $S(\Lambda)$ 子集间波动惩罚权重 | $0.25$ |
| $\gamma$ | $S(\Lambda)$ 投票冲突率惩罚权重 | $0.05$ |
| $\epsilon$ | 验收净标注收益提升门槛 | $0.01$ |
| $P$ | 连续拒绝早停耐心值 | $3$ |
