# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: ham召回极低：私人闲聊、短确认、计划提问三簇针对ham；spam用短码付费与数字密度。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_spam_numeric_push` | CoverageSynthesizer | 长数字串+推广动词，覆盖中奖/紧急兑现簇 |
| 新增 | `lf_ham_personal_chat` | CoverageSynthesizer | 私人闲聊口吻且无推广噪声，覆盖i'm/lor子簇 |
| 新增 | `lf_ham_plan_question` | CoverageSynthesizer | 问句含行程词且无数字推广，覆盖计划类ham |
| 新增 | `lf_spam_premium_reply` | CoverageSynthesizer | 发送至短码+资费+退订+奖品，付费推广短信 |
| 新增 | `lf_ham_ack_ping` | CoverageSynthesizer | 纯确认回复（ok/ok lor/yeah）短文本投ham |
