# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 靶向负类服务拒绝/价值后悔与正类热情背书，采用语篇净极性+模式；PrecisionSurgeon: 对低覆盖且删后涨分的正产品LF给删除/收紧；对高覆盖好评LF补最终否定守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_positive_product` | PrecisionSurgeon | 删后delta_q为正，精度低覆盖小，优先删除 |
| 修改 | `lf_pos_praise_lexicon` | PrecisionSurgeon | 补不再来/差评收尾/低预期守卫，保留高覆盖 |
| 新增 | `lf_neg_service_denial_pattern` | CoverageSynthesizer | 负类服务拒绝/等待投诉模式，覆盖结构簇 |
| 新增 | `lf_pos_enthusiasm_density` | CoverageSynthesizer | 正类热情密度+感叹，覆盖短评积极 |
