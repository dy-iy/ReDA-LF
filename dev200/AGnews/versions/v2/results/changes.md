# v1 → v2

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 针对Business低召回，重点补金融、宏观与公司动作；兼补科技与体育强线索。；PrecisionSurgeon: 两LF删除均降分，保留核心覆盖，仅补通用语境守卫收紧边界。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_technology_computing` | PrecisionSurgeon | 加财报/人力语境守卫，防公司商务新闻误判科技 |
| 新增 | `lf_sports_team_lexicon` | CoverageSynthesizer | 补体育队伍与赛事子簇：球队、球员、联赛、杯赛、比赛等。 |
| 新增 | `lf_business_finance_lexicon` | CoverageSynthesizer | 补商业财经微观测评：利润、销售、股价、并购等高精度词。 |
| 新增 | `lf_scitech_tech_lexicon` | CoverageSynthesizer | 补科技计算子簇：软件、芯片、互联网、设备等强技术词。 |
| 新增 | `lf_business_macro_lexicon` | CoverageSynthesizer | 补宏观经济子簇：通胀、失业、汇率、赤字、央行等。 |
