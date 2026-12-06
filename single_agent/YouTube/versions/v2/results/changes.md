# v1 → v2

本轮决策：新增 LF。当前验证覆盖约31%，主要缺口是大量短正常评论以及明确的“查看/搜索/订阅”号召和价格商品清单垃圾。本轮新增4个独立LF：两个高精度垃圾模式覆盖行动号召与商品清单，两个正常评论模式覆盖短评和一般情绪评价；所有正常评论规则都先排除链接、订阅、商业和引流词，主要误标风险是“check out”被用于正常推荐，以及情绪词出现在未显式推广的可疑文本中。

| 操作 | LF | 原因 |
| --- | --- | --- |
| 新增 | `lf_promo_call_to_action_spam` | 覆盖未被现有自我宣传规则识别的“check out this video”“check my channel”“subscribe to my page”“view like subscribe”“search up”等引流号召。 |
| 新增 | `lf_sales_listing_spam` | 覆盖多条价格、商品清单并配合 visit site、purchase online、website 等商业引导的垃圾评论。 |
| 新增 | `lf_short_harmless_ham` | 增加对短评、表情、艺人名或简短正面反应的正常评论覆盖，并排除链接、订阅、价格、频道和长数字串等垃圾线索。 |
| 新增 | `lf_general_public_sentiment_ham` | 扩展对较长情绪评价、怀旧和人物/作品评价的正常评论覆盖，同时排除明确推广、联系和商业引导。 |
