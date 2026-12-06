# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 补0类 URL/引用/支持性中性帖；补1类女性概括贬损与角色辱称

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_not_sexist_url_gender_no_insult` | CoverageSynthesizer | URL且含女性词且无辱称，投0；带负面概括则弃权 |
| 新增 | `lf_sexist_derogatory_female_terms` | CoverageSynthesizer | 女性角色辱称/复合贬损词，投1 |
| 新增 | `lf_not_sexist_supportive_lexicon` | CoverageSynthesizer | 含女性词且两项以上支持/中性积极词，无辱称投0 |
| 新增 | `lf_not_sexist_citation_context` | CoverageSynthesizer | 带引用/研究/新闻语境且无辱称，投0 |
