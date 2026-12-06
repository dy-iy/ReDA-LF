# v1 → v2

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 聚焦Business/World残差，用词表净分与结构规则互补覆盖。；PrecisionSurgeon: 收紧财报与科技触发词，删除高收益低精度LF，保留并守卫计算LF

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_technology_computing` | PrecisionSurgeon | 加入商业/法律/政治/劳工语境守卫，避免互联网等宽词误判 |
| 新增 | `lf_sports_match_lexicon` | CoverageSynthesizer | 体育强词加权、商业词扣分，覆盖联赛/赛事报道残差 |
| 新增 | `lf_business_finance_lexicon` | CoverageSynthesizer | 金融强词加权、体育词扣分，覆盖商业财报与市场类残差 |
| 新增 | `lf_tech_consumer_digital` | CoverageSynthesizer | 数字消费词+科技实体组合，覆盖消费电子与互联网科技残差 |
| 新增 | `lf_world_security_diplomacy` | CoverageSynthesizer | 安全/政府/国家词组合并扣体育词，覆盖国际政治残差 |
