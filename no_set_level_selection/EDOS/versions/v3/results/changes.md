# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 新增3条性别歧视泛化/刻板/辱称规则，2条非歧视中性问答与报道规则；PrecisionSurgeon: 收紧贬损特质邻接与URL中性误报，泛化负面加协同/指示/否定守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_not_sexist_url_report` | PrecisionSurgeon | URL中性LF补充censored slurs、贬损与物化句弃权守卫 |
| 修改 | `lf_sexist_generalized_negative` | PrecisionSurgeon | 限定泛化主语，排除指示代词、协同并列和否定语境 |
| 新增 | `lf_sexist_degrading_female_noun` | CoverageSynthesizer | 覆盖针对女性的辱称与污名化称谓 |
| 新增 | `lf_sexist_negative_women_generalization` | CoverageSynthesizer | 覆盖泛化贬低女性群体，排除否定句 |
| 新增 | `lf_sexist_female_stereotype` | CoverageSynthesizer | 覆盖女性刻板印象与角色贬低 |
