# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 负类聚焦：净极性、明确负向短语、等待/服务投诉；正类：褒义词净分与感叹语气结构

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_neg_never_return_phrase` | CoverageSynthesizer | 捕获不再回访、不值、别浪费钱等明确负向表态 |
| 新增 | `lf_pos_exclaim_enthusiasm` | CoverageSynthesizer | 感叹号密度+褒义词，匹配短评热烈推荐语用 |
| 新增 | `lf_lb_neg_long_review` | CoverageSynthesizer | 长评负向词净分，尾部总结段加权，覆盖混合褒贬 |
