# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 补足负类失望/价格/长文质疑与正类温情/感叹结构；PrecisionSurgeon: 边界收紧：服务/回访加负向守卫，短赞加否定与负向词过滤

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_pos_affective_warmth_balance` | MicroRepair | 加词边界防unprofessional/unhappy误配，并增加否定与尾部负面守卫。 |
| 新增 | `lf_neg_expectation_letdown_balance` | CoverageSynthesizer | 负类：失望与预期落空词尾加权净分 |
| 新增 | `lf_pos_exclaim_superlative_structure` | CoverageSynthesizer | 正类：多感叹号+强褒义词且少负词 |
| 新增 | `lf_neg_price_value_gripe_balance` | CoverageSynthesizer | 负类：价格不值/宰客抱怨尾加权 |
| 新增 | `lf_neg_long_question_complaint` | CoverageSynthesizer | 负类：长文多问号+负面词密集 |
