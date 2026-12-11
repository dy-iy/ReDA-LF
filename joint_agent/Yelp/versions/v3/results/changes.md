# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。JointAgent: 负类补服务失败、期待落空与态度退款模式；正类补短评与结尾推荐；三条问题LF加否定、转折与对冲守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_return` | JointAgent | 排除used to/wanted to love及后续转折、不再回头等反悔语境 |
| 新增 | `lf_pos_tail_recommend` | JointAgent | 正类：结尾推荐与回归意愿加权，负面少才投票，覆盖长文净正 |
| 新增 | `lf_neg_letdown_hype` | JointAgent | 负类：期待落空与旧爱失望语义，命中两类或多信号才判负 |
| 新增 | `lf_neg_wait_fail` | JointAgent | 负类：长等待+服务失败共现才判负，排除值得等待等正面语境 |
| 新增 | `lf_pos_short_verdict` | JointAgent | 正类：短评强正结论覆盖Great breakfast类，全否定守卫防误判 |
