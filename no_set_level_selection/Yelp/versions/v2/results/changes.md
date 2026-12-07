# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 补齐负类投诉叙事/结语与正类净极性、短文赞美三条互补子簇；PrecisionSurgeon: 三个正向LF删分均不利，改为补负面/转折守卫，保留覆盖并降低误伤。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_lexpos_net` | CoverageSynthesizer | 正类主簇：赞美词净分压制轻微负面，尾部加权 |
| 新增 | `lf_pos_short_praise` | CoverageSynthesizer | 正类短文/热情语气：惊叹+高密度好评且无负面词 |
| 新增 | `lf_neg_verdict_phrase` | CoverageSynthesizer | 负类：不再光顾/劝退等结论性高精度短语 |
| 新增 | `lf_lexneg_net` | CoverageSynthesizer | 负类残差：否定/服务失误词净分，尾部加权 |
| 新增 | `lf_neg_complaint_arc` | CoverageSynthesizer | 负类簇1：告知/等待/投诉叙事标记叠加负面净分 |
