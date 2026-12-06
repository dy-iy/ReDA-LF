# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 补召回ham为主，兼顾spam：3条ham语用/情感/闲聊，2条spam付费与促销CTA。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_promo_cta` | CoverageSynthesizer | 促销词与行动指令共现，覆盖spam中奖引流。 |
| 新增 | `lf_casual_net` | CoverageSynthesizer | 闲聊口语词多且无促销词，覆盖ham残差。 |
| 新增 | `lf_personal_feedback` | CoverageSynthesizer | 第一二人称加反馈/时间词且无促销，补ham。 |
