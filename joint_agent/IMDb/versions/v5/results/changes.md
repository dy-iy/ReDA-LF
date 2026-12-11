# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。JointAgent: 补充负面失望、转折、尾部净分与正面低调工艺赞扬规则；收紧三条问题LF并删除低值推荐规则。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_positive_recommendation` | JointAgent | delete_delta_q>0，误报多，删除可降噪 |
| 新增 | `lf_neg_contrast_verdict` | JointAgent | 转折后负面裁决：but/however/overall后接disappointing等才投负 |
| 新增 | `lf_neg_disappointment_balance` | JointAgent | 负面混合失望：长文净负分+尾部否定触发，覆盖Not good enough类 |
| 新增 | `lf_neg_tail_net_v3` | JointAgent | 尾部40%净负分投票，补负面长文尾巴与片尾总结 |
| 新增 | `lf_pos_understated_praise` | JointAgent | 低调正面：结尾worth/recommend/enjoyed且无强负面尾巴 |
