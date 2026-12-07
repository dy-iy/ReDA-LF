# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 覆盖ham的社交安排、提醒请求、物流问句、个人物品；spam的推广免责声明

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_spam_promo_disclaimer` | CoverageSynthesizer | 推广免责、二次联系、限时催拨等话术投spam |
| 新增 | `lf_ham_social_plan` | CoverageSynthesizer | 社交活动与出行词净分高且无促销词时投ham |
| 新增 | `lf_ham_reminder_request` | CoverageSynthesizer | 个人提醒、转告、接送等协作请求且无促销词投ham |
