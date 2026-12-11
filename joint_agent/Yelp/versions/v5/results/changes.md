# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。JointAgent: 负类召回落后：新增3条负向叙事/模糊贬损/服务复访规则与2条正向规则，并外科精修3条词典类边界

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_return` | MicroRepair | 扩展否定缩写与目标词守卫，排除can't wait/not only等正面例外，并加强转折边界 |
| 新增 | `lf_pos_contrast_resolve_positive` | JointAgent | 正类：让步后落回好评（不失望/超出预期/再来） |
| 新增 | `lf_neg_service_slow_repeat` | JointAgent | 负类：服务差+多次给机会/终判放弃，覆盖服务抱怨簇 |
| 新增 | `lf_neg_hedged_dismissal` | JointAgent | 负类：模糊贬损+尾段加权压过零星赞美才投负 |
| 新增 | `lf_neg_complaint_escalation` | JointAgent | 负类：投诉升级叙事（被告知/拒绝/失去生意）双线索才投负 |
