# v5 → v6

本轮决策：新增 LF。CoverageSynthesizer: 主攻ham残差：占位数字、闲聊确认、转发笑话；辅以成人收费与铃声回复垃圾。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_adult_premium_call_spam` | CoverageSynthesizer | 成人词+联系动作+计费词/订阅词，识别收费色情短信。 |
| 新增 | `lf_ringtone_reply_spam` | CoverageSynthesizer | 铃声/和弦词+回复/下载动作，识别铃声订阅垃圾。 |
| 新增 | `lf_placeholder_number_ham` | CoverageSynthesizer | 含&lt;#&gt;等匿名数字且无促销词，补ham占位簇。 |
| 新增 | `lf_forwarded_joke_ham` | CoverageSynthesizer | 含两个以上笑话/故事/朋友叙事标记且无促销，补ham转发。 |
| 新增 | `lf_casual_agreement_balance_ham` | CoverageSynthesizer | 短句多口语肯定词且无垃圾信号，补ham闲聊确认。 |
