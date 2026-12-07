# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准0类休闲闲聊/分析讨论与1类绝对概括、暴力、物化，模式+结构互补覆盖；PrecisionSurgeon: 三条LF均保留修复：demeaning_trait加词边界与并列排除；url_report扩充退让守卫；women_generalization收紧触发词要求负面谓词

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_not_sexist_url_report` | PrecisionSurgeon | 放宽贬损词与性别名间距并允许逆序，补负面谓词退让，减少漏判 |
| 修改 | `lf_sexist_demeaning_trait` | PrecisionSurgeon | 词边界去掉dumbass类误触，加否定与男女并列泛化守卫 |
| 新增 | `lf_sexist_absolute_generalization` | CoverageSynthesizer | 全称量词+女性词+负面绝对谓语，排除否定式 |
| 新增 | `lf_not_sexist_casual_banter` | MicroRepair | 新增女性与物化/贬损/注意力词共现守卫，命中即弃权，避免敌意调侃误投0 |
| 新增 | `lf_sexist_violence_deserving` | CoverageSynthesizer | 女性词与暴力动词同现，且带deserve/should等施暴合理化 |
