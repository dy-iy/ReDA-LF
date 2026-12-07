# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 双类均落后：净极性尾部加权、负向裁决短语、正向喜爱重看、转折尾句极性、数字评分映射，五路互补；PrecisionSurgeon: 三个LF删除均降分，保留并加否定/转折/语境守卫收紧边界。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_contrast_tail_verdict` | CoverageSynthesizer | 定位最后转折词，比较其后褒贬密度定最终结论 |
| 新增 | `lf_neg_verdict_lexicon` | CoverageSynthesizer | 负面裁决短语（无聊/浪费/演技差）集中即判负 |
| 新增 | `lf_net_polarity_tail_weight` | CoverageSynthesizer | 长评褒贬净分，结尾35%加权两倍，兼顾两类 |
| 新增 | `lf_pos_affection_rewatch` | CoverageSynthesizer | 喜爱与重看/推荐类短语，尾部加权判正向 |
