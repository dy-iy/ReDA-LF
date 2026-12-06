# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 本轮瞄准0类中性性别讨论与无女性目标粗口、1类绝对化贬损与物化，采用模式及净极性范式；PrecisionSurgeon: 收紧暴力目标与URL中性判断，补充去人性化/暴力守卫，保持高精度LF并减少误报。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_not_sexist_url_gender_no_insult` | PrecisionSurgeon | 补 censored slur、贬损角色与身体词守卫，避免URL下误判非性别歧视。 |
| 修改 | `lf_not_sexist_casual_advice` | PrecisionSurgeon | 补去人性化与针对女性暴力守卫，避免轻量口语线索误判非性别歧视。 |
| 新增 | `lf_not_sexist_profanity_no_female_target` | CoverageSynthesizer | 一般粗口但无女性目标词，覆盖0类争吵子簇并避误报 |
| 新增 | `lf_sexist_absolute_women_negative` | CoverageSynthesizer | 绝对化概括女性并接贬损谓词，覆盖1类泛化子簇 |
| 新增 | `lf_not_sexist_gender_symmetric_discussion` | CoverageSynthesizer | 男女对称比较句式且无贬损，覆盖0类性别差异讨论 |
