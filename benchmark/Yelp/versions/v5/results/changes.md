# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 聚焦负类混合失望/服务叙事/回头意愿残差与正类短评食物、价值满足；PrecisionSurgeon: 修复否定褒义误判、'推荐到极点'误判及回流意图误触发，收紧语境守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_neg_dismissal_pattern` | PrecisionSurgeon | 为 can't recommend 增加 enough/more/highly 正向语境放行。 |
| 新增 | `lf_pos_short_food_praise` | CoverageSynthesizer | 正类短评簇：简短食物/门店好评无贬义则判正 |
| 新增 | `lf_neg_hype_disappointment` | CoverageSynthesizer | 负类残差：不及预期/劝退的混合评论结论 |
| 新增 | `lf_neg_no_return_intent` | CoverageSynthesizer | 负类残差：明确表示不再光顾/后悔的收尾意图 |
| 新增 | `lf_pos_value_satisfaction` | CoverageSynthesizer | 正类价值簇：物有所值/满足感，抵消价格抱怨 |
