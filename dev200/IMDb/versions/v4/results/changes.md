# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖负类制作/叙事缺陷与低分评分，正类表演赞美与最佳/经典短语；PrecisionSurgeon: 收紧净极性尾部：需尾部正向且无负面定论；推荐式排除否定、他片推荐与怀旧语境

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_recommendation` | PrecisionSurgeon | 排除后续负面定论、他片推荐、怀旧滤镜与but not this |
| 新增 | `lf_neg_craft_defect_net` | CoverageSynthesizer | 负类工艺缺陷净分，尾部转折加权，覆盖差评长文 |
| 新增 | `lf_neg_narrative_flaws_tail` | CoverageSynthesizer | 负类叙事/节奏缺陷净分，尾部加权，覆盖无聊拖沓 |
