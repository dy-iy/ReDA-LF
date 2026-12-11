# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。JointAgent: 新增5条协同诈骗规则，覆盖求助、隐蔽联系、指名推荐与证言网络；问题LF收紧推广/怀疑守卫或删除。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_organic_market_debate_lexicon` | JointAgent | 加入更广推广/推荐/联系守卫，避免把诈骗链投成0 |
| 新增 | `lf_collusion_solicitation_net_lexicon` | JointAgent | 招揽+投资词同发言并跨发言扩散，过滤警告 |
| 新增 | `lf_collusion_testimonial_net_lexicon` | JointAgent | 证言/推广词净值高且多发言呼应，抑制怀疑 |
| 新增 | `lf_obfuscated_investment_contact` | JointAgent | 隐蔽社媒/电话+投资服务，要求跨发言 |
