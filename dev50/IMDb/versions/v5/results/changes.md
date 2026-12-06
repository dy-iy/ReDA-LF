# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补正类尾部结论与全篇净极性；用浪费/弃看语用模式补负类残差；PrecisionSurgeon: 收紧推荐LF的替代/反事实守卫；修复终句LF否定与强负短语误判

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_recommendation` | PrecisionSurgeon | 排除他片推荐与反事实语境，避免误报正面 |
| 修改 | `lf_struct_final_sentence_verdict` | PrecisionSurgeon | 否定负词不翻正，加入强负尾句与反事实守卫 |
| 新增 | `lf_pat_neg_waste_time_money` | CoverageSynthesizer | 浪费钱/时间与后悔短语，精准负类信号 |
