# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 主攻spam：社交链接刷屏、check out占有式引流、订阅+互动簇；ham补歌曲情感正负反应。；PrecisionSurgeon: 短好评LF需排除推广CTA、联系方式与评论诱饵，保留短句真赞美。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_short_positive_praise_ham` | PrecisionSurgeon | 增加通用推广、联系方式与评论诱饵守卫，避免误把引流当好评。 |
| 新增 | `lf_engagement_cluster_no_opinion` | CoverageSynthesizer | 订阅/频道+点赞评论分享等互动簇，且无多重个人感受。 |
| 新增 | `lf_negative_song_reaction_ham` | CoverageSynthesizer | 短句对歌曲/视频的负面个人反应，无推广与链接。 |
| 新增 | `lf_checkout_possessive_content` | CoverageSynthesizer | check out+占有词+视频/频道/翻唱等，精准抓引流。 |
| 新增 | `lf_song_emotion_lexicon_ham` | CoverageSynthesizer | 歌曲情感/回忆词净多且无推广词与链接，补ham长评。 |
