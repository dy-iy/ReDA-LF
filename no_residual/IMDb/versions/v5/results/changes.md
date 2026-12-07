# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 主攻正面召回：尾部加权净极性、情感背书、瑕不掩瑜转折；负面补工艺批评类。；PrecisionSurgeon: 三个LF删除收益均为负，故保守修复：补否定/让步/讽刺与尾部负面守卫，收紧触发条件。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_recommendation` | PrecisionSurgeon | 引述/条件式推荐误伤，尾部强负面判决时弃权 |
| 修改 | `lf_neg_boredom_dull_lexicon` | PrecisionSurgeon | 让步式 bored 与整体正面词误伤，增加对冲与正面判决抑制 |
| 新增 | `lf_neg_craft_critique_balance` | CoverageSynthesizer | 演技剧本节奏等工艺批评词尾部加权净负 |
| 新增 | `lf_pos_worthwhile_endorse_balance` | CoverageSynthesizer | 长评论尾部推荐/值得看语汇加权净分转正 |
| 新增 | `lf_pos_emotional_endorse_pattern` | CoverageSynthesizer | 第一人称喜爱/推荐/不失望等显式正面断言 |
