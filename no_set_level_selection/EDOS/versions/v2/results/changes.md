# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 补足not_sexist的URL/新闻与元讨论，及非脏词泛化贬损与短中性回应

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_not_sexist_url_report` | CoverageSynthesizer | 带URL/链接且无辱称与女性负面泛化的报道型文本判0 |
| 新增 | `lf_sexist_demeaning_trait` | CoverageSynthesizer | 性别词与nasty/miserable/stupid等贬义性状近距离共现判1 |
| 新增 | `lf_sexist_generalized_negative` | CoverageSynthesizer | women/girls+系动词+负面谓语的群体泛化贬损，否定句弃权 |
