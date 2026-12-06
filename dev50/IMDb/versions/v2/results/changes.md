# v1 → v2

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 双类召回均低：用净极性+尾段加权与显式定论短语互补覆盖长评。；PrecisionSurgeon: 保留强推荐并对must see/worth加否定与反讽守卫，同时给出删除候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_recommendation` | PrecisionSurgeon | 收紧为强推荐，加入否定/反讽/替代推荐守卫 |
| 新增 | `lf_struct_final_sentence_verdict` | CoverageSynthesizer | 语用收尾定论：末句净极性决定整体态度，双向 |
| 新增 | `lf_pat_neg_verdict_phrase` | CoverageSynthesizer | 负面定论短语：最差/浪费/劝退，含否定式褒扬豁免 |
| 新增 | `lf_lb_neg_net_tail` | CoverageSynthesizer | 负面净极性，后35%加权，覆盖长评贬义主导型 |
