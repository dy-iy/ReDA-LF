# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 主攻负面（卫生/等待/最终差评）与正面热情推荐，均用尾部加权净极性。；PrecisionSurgeon: 收紧3个LF的否定、转折与整体负面守卫；service另备删除

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_service` | PrecisionSurgeon | 增整体负面守卫：失望、推荐否定、食物差、过咸、宰客等 |
| 新增 | `lf_neg_slow_wait_service_balance` | CoverageSynthesizer | 负面：等待久、上菜慢、被忽视等服务失败 |
| 新增 | `lf_neg_hygiene_filth_balance` | CoverageSynthesizer | 负面：脏乱卫生线索净分占优，尾部加权 |
| 新增 | `lf_neg_final_verdict_never_again` | CoverageSynthesizer | 负面：永不回头/浪费钱等终结性差评结论 |
| 新增 | `lf_pos_consistent_praise_balance` | CoverageSynthesizer | 正面：全篇多褒词且几乎无实质负面 |
