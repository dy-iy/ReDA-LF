# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准Business制药与股市、Sci/Tech消费电子与科研发现残差，补体育人事交易；词表加语境正则。；PrecisionSurgeon: 三个LF删除收益均为负，采用边界收紧而非删除；重点抑制商业、法律、电信语境误触发。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_business_corporate_action` | PrecisionSurgeon | 用词边界和金融/科技守卫，抑制体育与科技并购误报。 |
| 新增 | `lf_sports_roster_moves` | CoverageSynthesizer | 覆盖教练聘用/球员交易/伤兵名单等体育人事类新闻。 |
| 新增 | `lf_tech_consumer_gadgets` | CoverageSynthesizer | 覆盖消费电子/影音设备类科技新闻，用设备词加产品语境。 |
| 新增 | `lf_business_pharma_health` | CoverageSynthesizer | 覆盖制药/生物科技公司类商业新闻，要求行业词加经营语境。 |
| 新增 | `lf_business_equities_market` | CoverageSynthesizer | 识别股指与个股涨跌行情报道，区别于汇率/能源商品LF。 |
