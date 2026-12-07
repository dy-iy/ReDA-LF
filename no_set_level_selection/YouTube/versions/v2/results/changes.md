# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 补 spam 分享样板/求赞链接/刷屏重复，ham 情感短评与第一人称共鸣

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_ham_affection_balance` | CoverageSynthesizer | 短评净正面情感且无推广线索，覆盖love/nice簇 |
| 新增 | `lf_spam_share_boilerplate` | CoverageSynthesizer | 覆盖分享默认文案与check out自有作品，指向spam |
| 新增 | `lf_spam_repetition_flood` | CoverageSynthesizer | 星号刷屏与同句反复堆砌，典型推广噪声 |
| 新增 | `lf_ham_personal_feeling` | CoverageSynthesizer | 第一人称共鸣/情绪反应且无引流，覆盖ham反应簇 |
