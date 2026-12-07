# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 主攻负面服务摩擦、等餐冷食、品质性价比三子簇，辅以正面菜品赞语与回访意向，重尾加权净极性。；PrecisionSurgeon: 修复3个LF：服务正例加负面收尾守卫；负面结论收紧条件与范围；短褒扬加转折守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_neg_verdict_phrase` | PrecisionSurgeon | 收紧过度宽泛的would recommend、steer clear匹配，加正面终评守卫 |
| 新增 | `lf_neg_interaction_friction` | CoverageSynthesizer | 负面cluster2服务互动摩擦：told/asked/said叠加否定与态度词 |
| 新增 | `lf_neg_wait_cold_arc` | CoverageSynthesizer | 负面cluster0等餐超时+冷食漏单叙事模式 |
| 新增 | `lf_neg_food_value_net` | CoverageSynthesizer | 负面cluster1菜品品质/性价比净负分，末段加权 |
| 新增 | `lf_pos_dining_praise_net` | CoverageSynthesizer | 正面cluster0/1菜品与体验赞语重尾净正分 |
