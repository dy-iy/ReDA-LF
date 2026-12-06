# v7 → v8

本轮决策：新增 LF。CoverageSynthesizer: 主攻ham残差：闲聊对冲、dont私人从句、wat/gt错拼、问候祝福、短事实叙述；均避开推广词。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_wat_typo_question_ham` | MicroRepair | 新增prem/ppm/长号码/按分钟计费等通用推广守卫，遇可疑即弃权。 |
| 新增 | `lf_dont_casual_clause_ham` | CoverageSynthesizer | dont/doesnt加私人代词且无推广词，覆盖私人否定闲聊。 |
| 新增 | `lf_greeting_wellwish_ham` | CoverageSynthesizer | 问候+祝福/good day/night结构，短文本且无推广词投ham。 |
| 新增 | `lf_personal_fact_phone_ham` | CoverageSynthesizer | 第一人称+phone/car/home/mins等生活事实，排除促销词补ham。 |
