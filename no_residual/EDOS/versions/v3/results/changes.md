# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准性别歧视普遍化/物化与反讽反驳，补充贬损词典与无女性指向的粗口。；PrecisionSurgeon: 收紧性物化过宽触发、扩充脏话LF性别守卫、丰富性别角色LF模式

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_not_sexist_general_profanity` | PrecisionSurgeon | 扩充性别相关词守卫,含wife/feminist/复数slut等,避免误投0 |
| 新增 | `lf_sexist_female_negative_lexicon` | CoverageSynthesizer | 女性指称叠加多个负面刻板词，净分达标才判歧视。 |
| 新增 | `lf_sexist_universal_generalization` | CoverageSynthesizer | 量化词+女性+负面属性，识别以偏概全的性别贬低。 |
| 新增 | `lf_sexist_commodification` | CoverageSynthesizer | 物化、交易化、贬值化女性表述，直接判为歧视。 |
| 新增 | `lf_not_sexist_profanity_no_female` | CoverageSynthesizer | 含粗口但无女性指向词与女性泛指，判为非歧视。 |
