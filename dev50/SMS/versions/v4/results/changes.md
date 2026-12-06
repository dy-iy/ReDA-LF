# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 聚焦ham残差：问答对话、日常叙事、占位符、情感反思、时间语境五簇，均排除推广线索。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_ham_daily_narrative` | CoverageSynthesizer | 第一人称日常动作叙事，排除推广词 |
| 新增 | `lf_ham_reflective_tone` | CoverageSynthesizer | 情感反思词≥2且带人称，覆盖感悟类ham |
