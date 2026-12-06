# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 主攻Sci/Tech的三个语义子集（科学发现、数码消费、问答式科普），并补充World外交王室与Business零售就业；PrecisionSurgeon: 科技科学LF删或收紧；体育队名LF用词边界计分并加语境守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_technology_science` | PrecisionSurgeon | 删除收益为正且精度0.5，边界修复仍难覆盖冲突 |
| 修改 | `lf_sports_team_lexicon` | PrecisionSurgeon | 用词边界计分并加游戏/法律/人物特稿守卫，降低球员泛词误触 |
| 新增 | `lf_scitech_discovery_lexicon` | CoverageSynthesizer | 科研主体、方法词和领域术语共同覆盖研究、医学与太空发现类新闻 |
| 新增 | `lf_business_retail_labor` | CoverageSynthesizer | 零售门店、雇员用工与并购股息三路词群的净覆盖，瞄准消费与劳工子簇 |
