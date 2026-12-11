# v1 → v2

本轮决策：新增 LF。JointAgent: 增补长文净极性、结尾判决与工艺褒贬覆盖；收紧三条问题LF的否定/条件/语境守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_pos_lexicon_balance` | JointAgent | 长文正向净极性，尾段总结加权，补正面召回 |
| 新增 | `lf_neg_lexicon_balance` | JointAgent | 长文负向净极性，尾段加权，覆盖负面残差主簇 |
| 新增 | `lf_neg_verdict_imperative` | JointAgent | 结尾祈使式劝退/警告判决，覆盖负面总结段 |
| 新增 | `lf_neg_critique_cluster` | JointAgent | 多项工艺缺陷聚合且排除否定式，覆盖负面残差 |
| 新增 | `lf_pos_praise_cluster` | JointAgent | 工艺/表演/剧本多层褒扬聚合，覆盖正面残差 |
