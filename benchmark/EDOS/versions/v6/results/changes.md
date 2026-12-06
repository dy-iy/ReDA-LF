# v5 → v6

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补强性别歧视泛化/角色/贬称与中性个人叙事、反驳语；PrecisionSurgeon: 收紧暴力LF的新闻/否定/元讨论守卫；休闲建议LF去掉泛化触发；对称讨论LF要求局部对称短语。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_sexist_violent_target_female` | PrecisionSurgeon | 暴力词需直接指向女性，排除新闻、否定、假设与元讨论。 |
| 新增 | `lf_sexist_women_stereotype_templates` | CoverageSynthesizer | 瞄准女性泛化刻板印象与角色贬低句式 |
| 新增 | `lf_sexist_demeaning_she_copula` | CoverageSynthesizer | 针对具体女性的贬损形容词与侮辱性判断 |
