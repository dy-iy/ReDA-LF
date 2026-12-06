# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 覆盖spam的评论诱饵、煽动促销、社交裸链；覆盖ham的怀旧时间感慨与第二人称粉丝反应。范式混合正则与线索词表。；PrecisionSurgeon: 收紧视频评价LF：排除订阅交换与评论互动诱导，并提供删除候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_video_opinion` | PrecisionSurgeon | 加入sub me与like this comment等通用诱导守卫，保留评价覆盖 |
| 新增 | `lf_nostalgia_time_reflection_ham` | CoverageSynthesizer | 用时间怀旧词加音乐媒体词识别真实年代感慨，排除推广。 |
| 新增 | `lf_urgency_social_proof_promo` | CoverageSynthesizer | 识别加入运动/成千好友/限时秘密视频等煽动性促销话术。 |
| 新增 | `lf_comment_bait_spam` | CoverageSynthesizer | 捕捉评论内请求点赞/顶评/读我求助的诱饵话术，且排除外链。 |
