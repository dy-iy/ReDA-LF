# v1 → v2

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准商业/科技落后类，新增财政词表、路透金融、科研语义、外交政治与体育阵容结构规则。；PrecisionSurgeon: 收紧商业财报触发，移除泛市场词，排除大宗商品行情。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_business_earnings` | PrecisionSurgeon | delta_q为正且泛市场误伤难简单修复，建议删除 |
| 新增 | `lf_sports_league_role` | CoverageSynthesizer | 联盟缩写+球员角色/球队名结构组合，精准识别体育稿。 |
| 新增 | `lf_business_market_lexicon` | CoverageSynthesizer | 商业财经词净分+后段加权，压过体育/科技/政治线索。 |
| 新增 | `lf_sci_research_lexicon` | CoverageSynthesizer | 科研/计算词净分高于商业体育，覆盖科技报道。 |
| 新增 | `lf_world_diplomacy_lexicon` | CoverageSynthesizer | 外交政治词净分占优，覆盖国际时政而不抢商业体育。 |
