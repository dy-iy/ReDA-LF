# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 负面类召回落后：3条阴性（温和差评、结尾判决、服务摩擦）和2条阳性（短最高级、热情长文）。；PrecisionSurgeon: 收紧三LF边界：限定否定推荐对象、拒绝回溯式反讽、要求纯正向尾部

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_neg_lukewarm_lexicon` | CoverageSynthesizer | 覆盖“just ok、失望、不划算”的温和负面子簇。 |
| 新增 | `lf_pos_superlative_short` | CoverageSynthesizer | 短文最高级或强烈推荐的阳性簇（含best短评）。 |
| 新增 | `lf_pos_enthusiasm_lexicon` | CoverageSynthesizer | 长文热情褒扬语篇，尾段加权，少负面词。 |
| 新增 | `lf_neg_service_friction_narrative` | CoverageSynthesizer | 被忽视、上错菜或久等的服务摩擦叙事。 |
| 新增 | `lf_neg_conclusion_lexicon` | CoverageSynthesizer | 结尾段判决负面但正文含褒义词的长评论。 |
