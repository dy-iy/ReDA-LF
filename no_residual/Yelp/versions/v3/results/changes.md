# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 负类补召回：劝退指令/温和劣评/退步对比；正类补短评热情与性价比种草；PrecisionSurgeon: 三条LF删除均为负收益，保留并加否定/转折守卫，收紧正词计数与尾部判定

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_overall_tail_balance` | PrecisionSurgeon | 删除负收益；对not worth/used to love等否定式正词加重罚并查尾部 |
| 新增 | `lf_neg_decline_comparison` | CoverageSynthesizer | 负面：不如从前/走下坡/失望对比型否定评价 |
| 新增 | `lf_pos_short_praise_balance` | CoverageSynthesizer | 正面：短评多正向褒义词且无转折/抱怨冲突 |
| 新增 | `lf_neg_consumer_directive` | CoverageSynthesizer | 负面：明确的劝退与后悔指令句，精度高 |
| 新增 | `lf_neg_mild_quality_balance` | CoverageSynthesizer | 负面：平淡/份量/环境等温和差评词净分，尾部加权 |
