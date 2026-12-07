# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 3条ham用无数字/日常/问候语，2条spam用付费订阅与紧急中奖，互补现有规则

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_ham_no_digit_private` | CoverageSynthesizer | 无数字、无网址且含私人代词/聊天词，判ham |
| 新增 | `lf_spam_paid_subscription` | CoverageSynthesizer | 付费订阅/短码指令/高费率号码，判spam |
| 新增 | `lf_ham_daily_personal` | CoverageSynthesizer | 日常活动+人称且排除促销词，判ham |
| 新增 | `lf_ham_greeting_courtesy` | CoverageSynthesizer | 问候/感谢/告别语且无长数字与订阅词，判ham |
