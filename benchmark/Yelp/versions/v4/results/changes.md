# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补召回滞后负面类：尾部结论/价格不值/否定褒义词；正面补尾部赞语与回头意愿。；PrecisionSurgeon: 收紧回归与推荐短语边界，修复褒词否定误判，保留高价值规则

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_weighted` | PrecisionSurgeon | 加入否定前缀与负面短语检测，避免褒词被否定或混评误判 |
| 新增 | `lf_neg_negated_praise` | CoverageSynthesizer | 否定+褒义词（not good/nothing special）判负 |
| 新增 | `lf_neg_price_value_complaint` | CoverageSynthesizer | 瞄准性价比不值/过贵类负面，显式短语高精度 |
| 新增 | `lf_pos_return_intent` | CoverageSynthesizer | 回头/常客意愿正信号，先排除否定回头语句 |
| 新增 | `lf_pos_tail_praise_lexicon` | CoverageSynthesizer | 中后段正向赞语密度高且负向稀少判正 |
