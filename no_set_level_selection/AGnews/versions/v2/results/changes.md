# v1 → v2

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补商业市场、公司行动、路透行情，兼体育比分与消费硬件；PrecisionSurgeon: 保留三个LF，清除商业/体育/政治误触发语境，收紧科技与科学证据门槛。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_world_politics` | PrecisionSurgeon | 增加商业/体育守卫，总统需政治语境，避免公司职务误报。 |
| 新增 | `lf_sports_score_context` | CoverageSynthesizer | 比分球队赛事词与板球测试赛上下文 |
| 新增 | `lf_business_market_lexicon` | CoverageSynthesizer | 市场汇率油价词表净分，补商业经济残差 |
| 新增 | `lf_tech_consumer_hardware` | CoverageSynthesizer | 游戏机芯片手机等消费硬件产品词 |
| 新增 | `lf_business_corporate_action` | CoverageSynthesizer | 公司并购股权交易结合企业主体上下文 |
