# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补负类执行失败/沉闷/劝退尾部，正类温情喜爱；PrecisionSurgeon: 收紧结尾极性、享受与转折三类LF的否定与他指边界

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_enjoyment` | PrecisionSurgeon | 匹配后加转折与结局否定守卫，混合评价不判正 |
| 修改 | `lf_pos_netpolarity_tail` | PrecisionSurgeon | 加劝退/否定守卫与否定感知计数，防他作好评与反转误伤 |
| 修改 | `lf_contrast_last_clause` | PrecisionSurgeon | 末句加他片推荐/外指守卫，防为别片叫好误判正 |
| 新增 | `lf_pos_charm_delight` | CoverageSynthesizer | 正类温情/可爱/家庭喜爱子簇，尾部回味加权 |
| 新增 | `lf_neg_avoid_imperative` | CoverageSynthesizer | 负类劝退祈使句子簇：avoid/skip/stay away/not worth |
