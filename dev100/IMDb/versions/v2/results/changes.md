# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 长评论残差：正负净极性词表+尾部加权、潜力/浪费套路、让步后判决，双类互补；PrecisionSurgeon: 收紧推荐触发：增加否定、转折和负面尾句近邻守卫，保留真实推荐。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_res_neg_net_lexicon` | CoverageSynthesizer | 负面词表净分，尾部35%加权2倍，否定翻转，净分≤-3且负面线索≥3才投负 |
| 新增 | `lf_res_pos_net_lexicon` | CoverageSynthesizer | 正面词表净分，尾部总结段2倍权重，净分≥3且正面线索≥3才投正 |
| 新增 | `lf_res_neg_concession_verdict` | CoverageSynthesizer | 让步/转折词后180字符窗口内负面净分判负，捕捉先扬后抑的最终裁决 |
| 新增 | `lf_res_pos_worth_endorse` | CoverageSynthesizer | 值得一看/推荐/时光检验类明确背书短语，排除not worth，正向高精度 |
| 新增 | `lf_res_neg_potential_waste` | CoverageSynthesizer | 未达预期/浪费/劝退类否定语用模式，长评结尾常见，精准覆盖负面 |
