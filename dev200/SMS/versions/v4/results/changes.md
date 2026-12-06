# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 聚焦ham残差：情感自述、俚语简写、占位符、道歉关系、友情转发。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_ham_html_entity_placeholder` | CoverageSynthesizer | HTML占位符与日常活动词，覆盖闲聊ham |
| 新增 | `lf_ham_slang_shorthand_net` | CoverageSynthesizer | 短信俚语/缩写双命中，排除促销与长数字 |
| 新增 | `lf_ham_apology_relationship` | CoverageSynthesizer | 道歉、哭泣、关系冲突短语，排除促销 |
