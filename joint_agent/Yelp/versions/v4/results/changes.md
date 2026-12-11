# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。JointAgent: 补负面服务叙事/尾段判负，收紧正面规则与三条问题LF边界

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_tail_recommend` | JointAgent | 尾段强负面否决、排除not good与best friend，末句否定则弃权 |
| 新增 | `lf_neg_final_verdict` | JointAgent | 尾段最终判负：绝不回头/不值/失望等结论句覆盖负面收尾 |
| 新增 | `lf_neg_service_narrative` | JointAgent | 瞄准负面服务叙事：告知/等待/绝不回头+负面词共现 |
| 新增 | `lf_pos_enthusiasm` | JointAgent | 强正面词密集+感叹/尾句热情，绕开泛泛好评与否定反讽 |
