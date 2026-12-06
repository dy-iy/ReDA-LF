# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 针对ham残差：道歉迟到、问候、第一人称计划、负面吐槽、短文本非正式，均带垃圾词防护。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_ham_short_informal` | CoverageSynthesizer | 短文本含hey/ok/lol/ugh等非正式标记且无垃圾特征，投ham。 |
| 新增 | `lf_ham_first_person_plan` | CoverageSynthesizer | 第一人称+等待/前往/取送等私人安排，排除促销与紧急词。 |
