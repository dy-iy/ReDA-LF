# v2 → v3

本轮决策：修改 LF。CoverageSynthesizer: 负类召回优先：三条负向规则覆盖对比净分、服务失败、失望裁决；两条正向补净分与推荐意图。；PrecisionSurgeon: 三个LF边界收紧：净正向加负判据，回归短语排歧，负判短语修误匹配。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_return` | PrecisionSurgeon | 排除used to/wanted to、推荐他家及负语境反讽，保留真实回归 |
