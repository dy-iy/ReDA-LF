# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 并行互补：1类覆盖女性泛化贬损、物化贬低、暴力威胁；0类覆盖性别议题分析讨论与短篇建议。；PrecisionSurgeon: 保留负增益LF并收紧边界：URL语境与引用语境补贬损/暴力守卫，性别角色LF扩充明确刻板模式。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_not_sexist_url_gender_no_insult` | PrecisionSurgeon | 删会降分应保留；补复数侮辱词与贬损邻近/忽视女性守卫，防止含URL贬女误判为0 |
| 修改 | `lf_not_sexist_citation_context` | PrecisionSurgeon | 补'all women are'、精神疾病/残障贬损、暴力威胁守卫，避免引用语境把泛化贬女判为0 |
| 新增 | `lf_not_sexist_casual_advice` | MicroRepair | 扩展贬损物化词根守卫，移除you should/try to等宽泛触发，保留强建议信号。 |
| 新增 | `lf_sexist_women_generalization` | CoverageSynthesizer | 全称女性+负面谓语的本质化贬损断言 |
| 新增 | `lf_sexist_violent_target_female` | CoverageSynthesizer | 女性指代与暴力威胁词共现，排除新闻司法语境 |
