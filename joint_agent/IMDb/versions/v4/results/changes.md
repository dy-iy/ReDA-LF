# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。JointAgent: 新增3条负面净情感/判词/个人失望规则，2条正面混合与安全推荐；精修正推荐与两词典规则，删冗余正推荐。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_lexicon_balance` | JointAgent | 加负尾守卫/否定跳过/尾段正面要求，提精度 |
| 新增 | `lf_pos_mixed_overall_positive` | JointAgent | 正面词净分+转折/尾段加权，覆盖褒贬混合正评 |
| 新增 | `lf_neg_personal_disappointment` | JointAgent | 第一人称失望体验模式，补负面召回 |
| 新增 | `lf_neg_net_balance_v2` | JointAgent | 负面净情感+尾部加权，覆盖长评负面残差 |
| 新增 | `lf_neg_verdict_phrases_v2` | JointAgent | 末段否定推荐/浪费/弃看短语，高精度负面判词 |
