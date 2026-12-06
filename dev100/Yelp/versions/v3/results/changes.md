# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补负评迟到/拒访/等待收费投诉，兼修推荐与低调好评净极性；PrecisionSurgeon: 收紧净值LF的否定与引述语境，避免混合评论误判；负判决LF剔除引述他人观点。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_net_balance` | PrecisionSurgeon | 增加否定前缀与引述过滤，提高净值阈值，避免混合评论误判 |
| 新增 | `lf_neg_nonreturn_warning` | CoverageSynthesizer | 未再光顾、不推荐、别去等明确负向意图短语 |
| 新增 | `lf_neg_wait_cost_complaint` | CoverageSynthesizer | 等待时长与收费不满联合投诉，覆盖时间/费用负评簇 |
| 新增 | `lf_pos_endorse_balance` | CoverageSynthesizer | 推荐/再来/值得等结论性正评，容忍前文小抱怨 |
