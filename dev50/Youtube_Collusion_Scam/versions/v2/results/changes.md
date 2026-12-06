# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 补0类反诈警示/价格争论/技术讨论三条，补1类见证净情感与私域引流两条，避免与既有LF重叠

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_testimonial_net_lexicon` | CoverageSynthesizer | 见证/导师赞美词净分高判1，反诈 skeptic 词占优判0，尾段加权 |
| 新增 | `lf_price_target_debate_no_pitch` | CoverageSynthesizer | 多人争论价位/市值/周期的行情串判0，无导师或联系方式 |
| 新增 | `lf_private_channel_hook_cluster` | CoverageSynthesizer | 多发言围绕私域联系方式+收益呼应判1，警示语境内不算 |
