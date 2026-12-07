# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补ham高重复情感短评与无推广短赞美，补spam短分享链接与点赞乞求及长推广密度。；PrecisionSurgeon: 收紧视频观点与互动诱导边界，排除CTA及个人喜好误报。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_video_opinion` | PrecisionSurgeon | 排除点赞评论、分享视频等CTA，保留对歌曲/视频的真实评价。 |
| 修改 | `lf_engagement_bait_cta` | PrecisionSurgeon | 将watch/check this收窄为my/our，拆分like this避免个人喜好误报。 |
| 新增 | `lf_short_emotional_no_promo` | CoverageSynthesizer | 短文本含喜爱赞美词且无任何推广线索，判正常。 |
