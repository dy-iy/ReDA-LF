# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖落后两类：新增女性负面概括、角色规训、性胁迫归责三种性歧模式，及反性歧谴责、中性报道两种非歧模式。；PrecisionSurgeon: 收紧性物化触发词，扩充女性贬义词并加否定/条件守卫，删除高噪声LF候选

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_sexist_female_negative_lexicon` | PrecisionSurgeon | 加否定/条件与双性别守卫，改邻接谓词匹配 |
| 修改 | `lf_not_sexist_profanity_no_female` | PrecisionSurgeon | 补全复数与常见女性贬称，避免误判0类 |
| 新增 | `lf_new_neutral_report_or_quote` | CoverageSynthesizer | 新闻/案件/研究式中性报道结构，含正式来源标记。 |
| 新增 | `lf_new_women_are_negative_predicate` | CoverageSynthesizer | 女性/女孩+负面谓语或全称概括，补全现有泛化盲区。 |
