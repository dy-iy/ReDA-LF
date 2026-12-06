# v6 → v7

本轮决策：新增 LF。CoverageSynthesizer: 本轮瞄准 World 冲突外交与 Business 财报/劳动力，及 Sports 赛果；采用多词共现模式避免单线索误报。；PrecisionSurgeon: 收紧技术门户、公司行动与公司法务触发，加入行业/政治守卫，去除泛化词误触。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_sports_match_context` | CoverageSynthesizer | 比分或三项以上赛事词，补 Sports 赛果与赛季语境。 |
| 新增 | `lf_world_lethal_conflict_report` | CoverageSynthesizer | 冲突伤亡报道：多伤亡词且含地点/军事词，补 World 硬新闻。 |
| 新增 | `lf_business_financial_metrics` | CoverageSynthesizer | 金融数字加财报词组合，补 Business 宏观与公司业绩。 |
| 新增 | `lf_business_labor_consumer_macro` | CoverageSynthesizer | 就业/消费/通胀多线索，覆盖 Business 劳动力与零售。 |
| 新增 | `lf_world_diplomatic_junta` | CoverageSynthesizer | 外交政变/软禁/军政府等短语组合，覆盖 World 国际政治残差。 |
