# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 针对正类工艺赞美/个人推荐及负类浪费-缺陷子簇，主要采用尾部加权净极性。；PrecisionSurgeon: 三条LF删除均为负收益，改用词边界匹配、否定与正面背书守卫收紧触发

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_netpolarity_tail` | PrecisionSurgeon | 扩大否定劝退正则，尾部出现强贬词则弃权，并要求正面证据集中在尾部 |
| 新增 | `lf_pos_mixed_tail_verdict` | CoverageSynthesizer | 正类：以转折词为条件，结算句净极性为正向 |
| 新增 | `lf_neg_waste_boredom_net` | CoverageSynthesizer | 负类：浪费或厌烦体验词做净极性分析，并扣除赞美词 |
| 新增 | `lf_neg_defect_phrase_net` | CoverageSynthesizer | 负类：集中统计演技、剧本、节奏缺陷短语的密度，再减去少量赞美 |
| 新增 | `lf_pos_craft_praise_net` | CoverageSynthesizer | 正类：用高泛化工艺赞美词做净极性分析，对末段加权，并处理否定 |
