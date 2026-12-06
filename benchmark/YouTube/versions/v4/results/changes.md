# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 覆盖spam多语种CTA/搜索引流/社交链接与ham短赞/第一人称乐评。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_short_appreciation_ham` | CoverageSynthesizer | 短句正面感叹或昵称式好评，排除推广线索。 |
| 新增 | `lf_multilingual_promo_cta` | CoverageSynthesizer | 西/法/葡语促销引导与订阅分享，补多语种spam。 |
| 新增 | `lf_search_directive_promo` | CoverageSynthesizer | 要求搜索/谷歌特定内容，典型引流spam。 |
