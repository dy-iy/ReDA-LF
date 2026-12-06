# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 长文本净情感尾部加权与显式判决短语，覆盖正负残差及混合转折结论。；PrecisionSurgeon: 收紧推荐/差评/强赞触发，排除混合、假设与非影片语境。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_pos_net_tail` | CoverageSynthesizer | 正面尾部加权净分，要求正词密度压过负词 |
| 新增 | `lf_neg_net_tail` | CoverageSynthesizer | 负面尾部加权净分，要求负词密度压过正词 |
| 新增 | `lf_neg_verdict_phrase` | CoverageSynthesizer | 负面判决短语：不值得/浪费/别推荐等显式负结论 |
| 新增 | `lf_neg_contrast_conclusion` | CoverageSynthesizer | 混合转折结论：but 后段负面占优则判负 |
| 新增 | `lf_pos_verdict_phrase` | CoverageSynthesizer | 正面判决短语：值得看/必看/别错过等显式推荐 |
