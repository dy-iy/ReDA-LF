# v1 → v2

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补负类服务/等待/性价比召回，补正类赞美与推荐回归，语篇净极性+显式模式互补。；PrecisionSurgeon: 收紧正产品/服务LF：排除否定、转折及强负面语境，提升精度。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_product` | PrecisionSurgeon | 正短语常出现在整体负面或转折句中，增加否定与负面语境守卫。 |
| 新增 | `lf_pos_praise_lexicon` | CoverageSynthesizer | 覆盖正类赞美长文，尾段与转折后加权，压过零星负面词。 |
| 新增 | `lf_neg_wait_value_lexicon` | CoverageSynthesizer | 瞄准负类等待久、价高量少、错单冷食等体验型抱怨。 |
| 新增 | `lf_neg_service_rude_pattern` | CoverageSynthesizer | 精准命中负类恶劣服务、粗鲁员工、绝不回头等强信号。 |
| 新增 | `lf_neg_complaint_lexicon` | CoverageSynthesizer | 覆盖负类长文抱怨，尾段与转折后加权，要求多负面线索。 |
