# v1 → v2

本轮决策：新增 LF。JointAgent: 聚焦spam长文自荐、频道订阅祈使与刷屏，另补ham短评情感与个人共鸣。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_short_affection_eval` | JointAgent | 短文本含爱/赞/遗憾等词且无推广链接，覆盖ham短评与情感表达。 |
| 新增 | `lf_check_creator_selfplug` | JointAgent | 识别第一人称创作内容+check/share等祈使，覆盖音乐/视频自荐spam。 |
| 新增 | `lf_personal_media_impact` | JointAgent | 识别makes me/reminds me等个人共鸣句，无推广线索时判ham。 |
| 新增 | `lf_repetitive_promo_burst` | JointAgent | 长文本重复三词组或星号刷屏且带推广词，覆盖刷屏式spam。 |
| 新增 | `lf_imperative_channel_subscribe` | JointAgent | 礼貌祈使+订阅/访问自己的频道或页面，覆盖频道交换类spam。 |
