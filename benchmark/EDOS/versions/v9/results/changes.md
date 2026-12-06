# v8 → v9

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补强sexist负面泛化/贬损/物化三簇，兼顾not-sexist中性闲聊与正面框架；PrecisionSurgeon: 三LF均保留：暴力LF加转述守卫，负向LF补女性词，第三人称LF加引用否定守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_not_sexist_no_female_reference` | PrecisionSurgeon | 补 vag/maternal/foid/hag 等女性指向词，减少漏判负向 |
| 新增 | `lf_sexist_quantified_female_negative` | CoverageSynthesizer | 瞄准sexist群组泛化簇，量词+女性+负面谓词 |
| 新增 | `lf_not_sexist_casual_gender_chat` | MicroRepair | 加脏话、能力否定、身材/年龄物化等通用守卫，收紧 casual 误判。 |
