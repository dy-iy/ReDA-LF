# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 长文本尾段净极性双向补覆盖，配合否定/推荐句式与负面质量词密度；PrecisionSurgeon: 收紧推荐词否定/转折守卫，为净极性加否定翻转，为负向判词加归因与转折守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_neg_tail_verdict_lex` | CoverageSynthesizer | 瞄准负面长评尾段总结，负词加权压制零星褒词 |
| 新增 | `lf_neg_dismissal_pattern` | CoverageSynthesizer | 负面长评中的明确劝退、后悔与浪费时间句式 |
| 新增 | `lf_pos_tail_verdict_lex` | CoverageSynthesizer | 正面长评尾段推荐与喜爱词加权，抵消中性铺垫 |
| 新增 | `lf_neg_critique_density_lex` | CoverageSynthesizer | 负面评论中剧情/表演质量贬词密度高且褒词少 |
| 新增 | `lf_pos_endorsement_pattern` | CoverageSynthesizer | 正面明确背书、值得一看与惊讶好评的固定表述 |
