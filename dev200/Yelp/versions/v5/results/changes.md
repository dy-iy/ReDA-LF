# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准负类残差：关门、易主下滑、转折尾部净负；正类补价格价值与食物风味。；PrecisionSurgeon: 收紧赞美LF：增加低星、最终负向决定及体验抱怨守卫，减少混合评论误报。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_praise_lexicon` | PrecisionSurgeon | 增加低星、最终负向决策与嘈杂/弱饮品等通用守卫，保留核心正面覆盖。 |
| 新增 | `lf_neg_tail_contrast_net` | CoverageSynthesizer | 长评先褒后贬、尾部负向占比高时判负，覆盖混合转折残差 |
| 新增 | `lf_pos_value_price_balance` | CoverageSynthesizer | 正类价格价值满意，如值得、实惠、乐意付费，覆盖价格正面残差 |
| 新增 | `lf_neg_ownership_decline` | CoverageSynthesizer | 易主或换管理层后品质下滑、怀念旧店，覆盖主人/管理残差 |
| 新增 | `lf_neg_business_closure_state` | CoverageSynthesizer | 识别停业、关门、不再营业等负类高精度表述，覆盖关门残差 |
