# v2 → v3

本轮决策：新增 LF。JointAgent: 新增负向净判决/劝阻/潜力落空与正向尾段/情感平衡，并精修三条正向规则边界

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_neg_tail_net_verdict` | JointAgent | 负向尾部净极性，覆盖长评整体差评与转折后批评 |
| 新增 | `lf_neg_potential_failure` | JointAgent | 潜力落空/失望/执行失败线索，覆盖混合褒贬后差评 |
| 新增 | `lf_pos_final_verdict` | JointAgent | 末段正向总结/推荐且无避雷短语，覆盖结尾定调 |
| 新增 | `lf_neg_deterrent_phrase` | JointAgent | 显式劝阻/避雷/浪费时间，覆盖明确负面结论 |
| 新增 | `lf_pos_enjoyment_tail` | JointAgent | 正向尾部净情感，覆盖长评结尾推荐与愉悦体验 |
