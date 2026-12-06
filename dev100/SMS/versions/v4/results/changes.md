# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 瞄准 ham 残差：问候闲聊、未来安排、口语错拼、占位符私聊与净情感极性，主用结构化与词典平衡范式。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_ham_casual_greeting` | CoverageSynthesizer | 问候语加口语追问/应答，且无促销词，判 ham。 |
| 新增 | `lf_ham_typo_relational` | CoverageSynthesizer | 短信体错拼缩写加关系性口语词，无促销，判 ham。 |
| 新增 | `lf_ham_personal_future_plan` | CoverageSynthesizer | 第一人称未来/接送/碰面安排，配合时间词，无推销。 |
