# v2 → v3

本轮决策：修改 LF。CoverageSynthesizer: 正类召回落后，主攻正面4条：褒义净分、情感冲击、值得一看、主创称赞；负类补1条厌倦后悔。；PrecisionSurgeon: 三个 LF 删除后均降分，故改收紧：加否定、条件和假想语境守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_recommendation` | PrecisionSurgeon | 排除整体负面判词、条件式反讽及推荐他片语境 |
| 修改 | `lf_contrast_tail_verdict` | PrecisionSurgeon | 尾部极性词加否定翻转，并过滤but的非转折用法 |
