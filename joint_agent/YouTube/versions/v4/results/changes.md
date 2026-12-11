# v3 → v4

本轮决策：新增 LF。JointAgent: 本轮聚焦spam残差：新增搜索引流、评论点赞诱导、调查赚钱、短链混淆及怀旧ham规则。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_comment_upvote_bait` | JointAgent | 识别“thumb/upvote this comment”等评论点赞诱导。 |
| 新增 | `lf_nostalgia_year_viewing` | JointAgent | 识别含年份的怀旧观看/聆听ham，排除推广CTA。 |
| 新增 | `lf_search_checkout_cover` | JointAgent | 识别“check out+搜索+作品”式引流，覆盖cover推广残差。 |
