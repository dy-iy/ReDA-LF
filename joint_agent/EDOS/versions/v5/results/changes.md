# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。JointAgent: 新增暴力/非人化/从属化与反性别歧视、男性靶向规则；收紧三条问题LF边界。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_res_zero_neutral_short_question` | JointAgent | 辱称覆盖复数/脏话变体，加入dogshit、训练、忠诚、外貌守卫。 |
| 修改 | `lf_res_zero_casual_banter` | JointAgent | 补强辱称复数、SMV/训练/外貌贬损等守卫，避免性歧视句误判0。 |
| 新增 | `lf_add_violence_slur_target` | JointAgent | 落后类1：女性辱称或女性宾语+暴力动词，排除新闻与自指。 |
| 新增 | `lf_add_dehumanize_copula` | JointAgent | 类1：女性与动物/物品/肉块等同的非人化等同句，排除反驳句。 |
| 新增 | `lf_add_men_targeted_critique` | JointAgent | 类0：攻击对象是男性而非女性的批评，且无女性贬损。 |
