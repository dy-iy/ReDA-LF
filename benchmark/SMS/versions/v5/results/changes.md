# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 聚焦ham残差：问候祝福、闲聊表情、个人提问与got叙事，辅以广告披露spam。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_personal_question_ham` | CoverageSynthesizer | 个人化疑问句且无促销/号码，投ham。 |
| 新增 | `lf_personal_got_ham` | CoverageSynthesizer | 第一人称got/guess叙事，补状态类漏召回，投ham。 |
