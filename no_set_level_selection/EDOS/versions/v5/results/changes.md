# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖0类约会建议/描述分析/短中性回复，1类直接辱骂与集体贬低。；PrecisionSurgeon: 收紧三LF边界：特质需直接修饰女性，泛化需排除引用/否定，URL报告遇性别歧视线索改弃权。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_not_sexist_url_report` | PrecisionSurgeon | 保留URL非性别歧视判定，但遇slur、泛化或归咎女性时弃权。 |
| 新增 | `lf_sexist_hostile_direct_slur` | CoverageSynthesizer | 女性辱称叠加第二人称或命令式敌意，瞄准1类直接攻击。 |
| 新增 | `lf_not_sexist_short_neutral_reply` | CoverageSynthesizer | 短中性回应含确认/礼貌词且无性别贬损，补充0类短文本。 |
| 新增 | `lf_sexist_collective_devaluation` | CoverageSynthesizer | 全称量化女性+负面评价/贬低，瞄准1类集体贬低簇。 |
