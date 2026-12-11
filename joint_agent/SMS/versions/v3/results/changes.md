# v2 → v3

本轮决策：新增 LF。JointAgent: 新增3条ham与2条spam互补规则，并收紧个人聊天规则以排除推广与号码。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_spam_subscription_charge` | JointAgent | 覆盖spam订阅扣费/铃声推广；付费词加回复/网址/短码组合。 |
| 新增 | `lf_spam_urgent_cash_landline` | JointAgent | 覆盖spam紧急领奖/现金假日类；急迫+奖励+09电话或领取动作。 |
