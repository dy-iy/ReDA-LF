# v1 → v2

本轮决策：新增 LF。JointAgent: 补负面净分/避雷/衰退与正面推荐，收紧阳性LF防转折与污染误伤

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_pos_lexicon_balance` | JointAgent | 长评论正面净分+转折加权，补正面召回 |
| 新增 | `lf_neg_lexicon_balance` | JointAgent | 长评论负净值+转折后加权，补负面召回 |
| 新增 | `lf_neg_avoid_advice` | JointAgent | 避雷劝退短语精准判负 |
| 新增 | `lf_pos_recommend_strong` | JointAgent | 强推荐正向短语补正面覆盖 |
| 新增 | `lf_neg_decline` | JointAgent | 今不如昔/失望叙事负面 |
