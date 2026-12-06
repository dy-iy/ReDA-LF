# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 主攻ham闲聊、短回复与安排问句，辅以计费续费及推广链接spam

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_promo_url_spam` | CoverageSynthesizer | URL叠加多个推广词投spam |
| 新增 | `lf_casual_chat_balance_ham` | MicroRepair | 新增高费率号、按分钟计费及成人引流组合守卫，强垃圾信号时弃权 |
| 新增 | `lf_short_casual_reply_ham` | CoverageSynthesizer | 短回复确认语投ham，链接数字促销一票否决 |
| 新增 | `lf_arrangement_question_ham` | CoverageSynthesizer | 约会时间地点问句投ham，排除计费与推广词 |
