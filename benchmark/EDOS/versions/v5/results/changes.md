# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补sexist去人化/本质贬低/跨性别排斥，及非性别歧视元批评与家庭提及。；PrecisionSurgeon: 暴力LF加新闻/疑问/否定守卫；两个not_sexist LF补女性贬称与概括排除。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_not_sexist_url_gender_no_insult` | PrecisionSurgeon | 扩充贬称并增加女性概括/贬低模式，再放行0。 |
| 修改 | `lf_sexist_violent_target_female` | PrecisionSurgeon | 加入新闻/疑问/否定/条件守卫，保留直接暴力威胁。 |
| 修改 | `lf_not_sexist_profanity_no_female_target` | PrecisionSurgeon | 扩充女性贬称与性别标记，避免漏判后投票0。 |
| 新增 | `lf_not_sexist_family_personal_reference` | CoverageSynthesizer | 含家人/自我女性指称且无贬义词时判为非性别歧视。 |
| 新增 | `lf_not_sexist_meta_accusation` | CoverageSynthesizer | 识别指责他人性别歧视的元讨论，无slur时判非歧视。 |
