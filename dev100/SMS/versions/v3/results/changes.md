# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 针对ham残差簇：口语填充、计划问句、拼写变体、道歉软化；另补spam费用诱导。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_spam_cost_action` | CoverageSynthesizer | spam费用诱导：费用表述+text/call动作+数字 |
| 新增 | `lf_ham_apology_soft` | CoverageSynthesizer | ham道歉软化：sorry/my bad等，排除促销 |
| 新增 | `lf_ham_typo_chat` | CoverageSynthesizer | ham拼写变体：gud/lol/u等≥2个，排除推广 |
| 新增 | `lf_ham_plan_question` | CoverageSynthesizer | ham计划/问句：人称+计划动词+疑问，排除促销 |
