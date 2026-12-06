# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 负面残差为主：对比/尾部加权净极性、显式否定褒词、终评判决短语；正面补净极性与感叹号语用

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_pos_enthusiasm` | CoverageSynthesizer | 正面：感叹号语用+高密度褒词且无否定终评，抓热情短评 |
| 新增 | `lf_neg_net_balance` | CoverageSynthesizer | 负面：转折后与文本尾部加权净极性，覆盖长文褒贬混合 |
| 新增 | `lf_neg_verdict_pattern` | CoverageSynthesizer | 负面终评：不值/浪费/不会再来/有保留推荐等结局短语 |
| 新增 | `lf_neg_negated_praise` | CoverageSynthesizer | 负面：否定+褒义词（wasn't good/didn't like），补现规则遗漏 |
| 新增 | `lf_pos_net_balance` | CoverageSynthesizer | 正面：尾部与转折后加权净极性，抓长文最终好评 |
