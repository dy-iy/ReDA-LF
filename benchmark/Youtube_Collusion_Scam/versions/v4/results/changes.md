# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 3条瞄准class0行情/频道闲聊净极性，2条瞄准class1私聊引流与代词见证链；PrecisionSurgeon: 收紧加密行情LF的0票边界：有推广/见证/引流/求助则弃权。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_crypto_market_banter` | PrecisionSurgeon | 出现推广、见证、引流或求助时不再投0，改为弃权。 |
| 新增 | `lf_market_vs_solicitation_net` | CoverageSynthesizer | 长篇行情词净分高且零引流词判0，尾段加权 |
| 新增 | `lf_pronoun_mentor_chain` | CoverageSynthesizer | 多名发言者用代词称颂同一导师并涉资金收益判1 |
| 新增 | `lf_dm_channel_promo_with_testimony` | CoverageSynthesizer | 营销式昵称或私信引流语叠加获利见证判1 |
| 新增 | `lf_channel_meta_critique` | CoverageSynthesizer | 围绕频道视频标题内容的多发言批评且无引流判0 |
