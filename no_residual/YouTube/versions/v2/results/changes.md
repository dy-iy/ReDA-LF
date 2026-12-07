# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 补抓招募引流、长文促销与短视频赞美/剧情讨论，兼顾两类。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_short_praise_approval` | CoverageSynthesizer | 短句纯赞美/喜爱评价，排除促销与负面词。 |
| 新增 | `lf_engagement_bait_cta` | CoverageSynthesizer | 覆盖显式求关注/求点击的推广号召，区别于单纯自推。 |
| 新增 | `lf_long_promo_boilerplate` | CoverageSynthesizer | 长文本且多促销信号共现，抓商业软文与广告。 |
| 新增 | `lf_social_recruit_spam` | CoverageSynthesizer | 识别交友、互粉、加群等社交招募式垃圾推广。 |
