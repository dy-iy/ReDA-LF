# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。JointAgent: 增补4条ham边界规则与1条奖品诈骗规则，并收紧订阅扣费LF误伤。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_spam_subscription_charge` | JointAgent | 收紧订阅扣费触发，排除私人call/msg/me与日常安排。 |
| 新增 | `lf_ham_casual_reaction` | JointAgent | 用口语反应词与第一人称覆盖闲聊ham。 |
| 新增 | `lf_ham_first_person_narrative` | JointAgent | 覆盖第一人称叙事ham，排除奖品/短码等强spam信号。 |
| 新增 | `lf_ham_personal_msg_request` | JointAgent | 识别私人call/msg请求，排除短码垃圾。 |
| 新增 | `lf_ham_schedule_casual` | JointAgent | 覆盖约时间/出行ham，避免与促销短码冲突。 |
