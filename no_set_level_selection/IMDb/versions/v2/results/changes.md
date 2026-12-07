# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 双类召回均落后：三条词典净极性/转折尾段覆盖长评混合态度，两条精准裁决短语补高精度边界；PrecisionSurgeon: 三个LF删除均亏分；统一加否定、假设与负面语境守卫，收紧误触发。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_pos_net_polarity` | CoverageSynthesizer | 正面显著词净分占优且尾段强化，判正面 |
| 新增 | `lf_neg_net_polarity` | CoverageSynthesizer | 负面显著词表净分占优，尾段加倍权重判负面 |
| 新增 | `lf_pos_verdict_phrase` | CoverageSynthesizer | 强烈推荐/必看/杰作等结论短语，带否定前置守卫 |
| 新增 | `lf_neg_verdict_phrase` | CoverageSynthesizer | 显式劝退/浪费/最差短语，高精度负面结论 |
| 新增 | `lf_contrast_tail_negative` | CoverageSynthesizer | 先褒后贬：末尾转折词之后负面占优判负面 |
