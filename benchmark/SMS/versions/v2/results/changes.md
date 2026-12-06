# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 本轮补 ham 短确认、闲聊、行程问答三簇，并用短码付费与链接邀请覆盖 spam 残差。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_premium_shortcode_spam` | CoverageSynthesizer | 多数字＋发送/回复动作＋费率或短码/信箱，判 spam。 |
| 新增 | `lf_logistics_question_ham` | CoverageSynthesizer | 含出行/见面/地址类口语且发问，无推广词，判 ham。 |
| 新增 | `lf_chatty_balance_ham` | CoverageSynthesizer | 对话人称与日常词净多、无促销词，判 ham。 |
| 新增 | `lf_link_invite_spam` | CoverageSynthesizer | 链接/网址＋回复点击交友下载等引流动作，判 spam。 |
| 新增 | `lf_ack_short_ham` | CoverageSynthesizer | 极短确认语（ok/lor/yeah等）且无其他实词，判 ham。 |
