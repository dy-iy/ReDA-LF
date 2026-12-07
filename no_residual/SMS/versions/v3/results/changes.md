# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 补ham长尾：私人疑问/第一人称叙事/语气词；加冠名促销广播

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_net_promo_personal` | CoverageSynthesizer | 促销词与私人词净分对比，双向边界投票 |
| 新增 | `lf_ham_discourse_particles` | CoverageSynthesizer | 语气助词lah/lar/lor等为私人聊天强信号 |
| 新增 | `lf_ham_personal_question` | CoverageSynthesizer | 含问号且指向对方的私人问询，无数字推广词 |
| 新增 | `lf_ham_first_person_narrative` | CoverageSynthesizer | 第一人称叙述日常或情绪，排除促销与号码 |
