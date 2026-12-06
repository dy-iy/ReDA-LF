# v5 → v7

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准正类第三人称辱称、女性负面概括、厨房服从及负类无女性指称、恋爱建议残差子簇，模式+结构互补。；PrecisionSurgeon: 收紧暴力、休闲建议与对称讨论三个LF的误伤边界，保留核心覆盖价值。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_not_sexist_casual_advice` | PrecisionSurgeon | 在判0前拦截女性负面概括、身体羞辱与贬损，避免被口语词误导。 |
| 修改 | `lf_sexist_violent_target_female` | PrecisionSurgeon | 要求暴力指向女性对象，排除自伤、体育赛事、习语及法律新闻语境。 |
| 新增 | `lf_sexist_third_person_female_slur` | CoverageSynthesizer | 第三人称女性代词或名词与辱称共现，补足直接辱骂覆盖。 |
| 新增 | `lf_not_sexist_no_female_reference` | CoverageSynthesizer | 无任何女性指称且无性别贬损/暴力线索时判非性别歧视。 |
| 新增 | `lf_sexist_women_negative_generalization` | CoverageSynthesizer | 女性群体与负面概括、物化或性义务表述共现，排除否定式。 |
