# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。JointAgent: 新增4条垃圾推广规则并精修视频观点LF，防互动诱饵误判。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 删除 | `lf_video_opinion` | JointAgent | delete_delta_q为正且易被互动诱饵误用，删除候选可纠错。 |
| 新增 | `lf_short_affect_reaction` | JointAgent | 覆盖短篇个人情绪/评价类正常评论，排除推广线索。 |
| 新增 | `lf_channel_cta_bundle` | JointAgent | 覆盖多CTA捆绑频道/视频导流的推广评论。 |
| 新增 | `lf_price_listing_promo` | JointAgent | 覆盖多价格商品清单和购买引导型垃圾推广。 |
