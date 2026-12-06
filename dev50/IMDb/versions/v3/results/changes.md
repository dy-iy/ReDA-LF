# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 负类残差：分句加权净极性、回避式劝退短语、转折降级；正类：尾段赞誉净分与必看短语；PrecisionSurgeon: 修复正向推荐的条件式/推荐他片误判；句尾判决加否定翻转

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_struct_final_sentence_verdict` | PrecisionSurgeon | 加否定翻转计数，修复wasn't good类误判 |
| 新增 | `lf_new_pat_neg_contrast_downgrade` | CoverageSynthesizer | 末个转折词后仅剩贬义词、无褒义回收，判为否定降级 |
| 新增 | `lf_new_pat_neg_avoid_recommend` | CoverageSynthesizer | 劝退式短语：别浪费时间、不值一看、别推荐，精准判负 |
