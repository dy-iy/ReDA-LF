# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 主攻ham残差：私人计划/不确定反思、随意祈使、问候、等待地点；辅以商业披露垃圾。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_spam_commercial_disclosure` | CoverageSynthesizer | 商业披露/订阅/退订/费率提示，补获披露型垃圾 |
| 新增 | `lf_ham_personal_logistics_place` | CoverageSynthesizer | 等待/地点/接送等私人安排，无数字推广则ham |
| 新增 | `lf_ham_casual_imperative_advice` | CoverageSynthesizer | 随意祈使/建议句，排除推广词，覆盖个人叮嘱ham |
| 新增 | `lf_ham_casual_greeting_tc` | CoverageSynthesizer | gud/good问候与tc/gn收尾，覆盖寒暄类ham |
