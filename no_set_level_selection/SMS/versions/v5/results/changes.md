# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 本轮主攻ham残差：短确认、关怀提醒、方言助词与极短闲聊，另补成人付费spam。；PrecisionSurgeon: 个人词LF加入付费短码、网址、订阅等强垃圾守卫，命中即弃权以保精度。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_ham_lexicon_balance_personal` | PrecisionSurgeon | 增加090短码、p/msg、网址、订阅等通用垃圾守卫，命中即弃权。 |
| 新增 | `lf_ham_short_casual_no_commercial` | CoverageSynthesizer | 极短口语消息且无网址/数字/推广词，覆盖短确认类ham。 |
| 新增 | `lf_ham_casual_ack_short` | CoverageSynthesizer | 短消息含确认/关心词且无推广信号，覆盖ok/just/thanks类ham。 |
| 新增 | `lf_spam_adult_ring_cost` | CoverageSynthesizer | 成人内容搭配ring/call/短码/收费，补spam付费诱导。 |
| 新增 | `lf_ham_casual_particles` | CoverageSynthesizer | lor/lah/da/gud等口语助词，覆盖方言化闲聊ham。 |
