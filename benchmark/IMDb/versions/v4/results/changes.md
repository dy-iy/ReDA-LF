# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准负/正残差：失望浪费、书改落差、尾部总结；4条净极性+1条改编模式，兼顾两类。；PrecisionSurgeon: 收紧正向净尾与观看价值触发，增加否定、条件、负面结论守卫；负向尾词加强优势阈值。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_worth_watching` | PrecisionSurgeon | 加入条件式、仅一次、负面结论守卫，防混合评论误触发 |
| 新增 | `lf_neg_lex_disappointment` | CoverageSynthesizer | 负类残差：失望/浪费/混乱词净分，尾部加权。 |
| 新增 | `lf_pos_lex_praise` | CoverageSynthesizer | 正类残差：强褒奖与推荐词净分，尾部加权。 |
| 新增 | `lf_neg_adaptation_comparison` | CoverageSynthesizer | 负类书改片落差：改编抱怨+负面词双条件。 |
| 新增 | `lf_neg_tail_letdown` | CoverageSynthesizer | 负类尾部总结：后悔/浪费/不推荐短语。 |
