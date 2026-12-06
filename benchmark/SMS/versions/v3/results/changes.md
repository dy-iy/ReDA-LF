# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 主打ham残差：占位符闲聊、第一人称状态、问候关怀、个人词汇平衡；辅以付费聊天引流spam。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_first_person_state_ham` | CoverageSynthesizer | 第一人称状态或感受表达，排除促销与长号码后判ham。 |
| 新增 | `lf_personal_net_balance_ham` | CoverageSynthesizer | 个人/闲聊词≥2且无促销/链接/长号码时判ham。 |
| 新增 | `lf_premium_chatline_spam` | CoverageSynthesizer | 聊天邀约+长号码或按分钟计费线索，判付费聊天spam。 |
| 新增 | `lf_placeholder_convo_ham` | CoverageSynthesizer | 含占位符且带闲聊标记、无促销链接长号码时判ham。 |
