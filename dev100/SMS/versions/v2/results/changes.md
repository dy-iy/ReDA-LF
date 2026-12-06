# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 补足ham日常私聊与确认短句，并用premium-rate、长促销数字结构覆盖spam

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_spam_long_promo_digits` | CoverageSynthesizer | 长文本多数字且多促销词，判spam |
| 新增 | `lf_ham_personal_chat` | CoverageSynthesizer | 第一人称/聊天词多且无促销词和数字，判ham |
| 新增 | `lf_ham_short_ack` | CoverageSynthesizer | 极短确认、附和或道谢，判ham |
