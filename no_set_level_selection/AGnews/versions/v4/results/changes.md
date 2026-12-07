# v3 → v4

本轮决策：新增 LF。CoverageSynthesizer: 补齐Business假日零售与并购、World外交与亚洲议题、科技设备格式残差；PrecisionSurgeon: 三人均需保留并收紧边界：科技LF加商业/观点守卫，体育LF加财经守卫，任命LF要求任命事件并排除体育/科技语境。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_tech_device_format` | CoverageSynthesizer | 蓝光/半导体/手持设备等硬件格式词，补科技消费电子簇 |
| 新增 | `lf_world_asia_trade_disaster` | CoverageSynthesizer | China/亚洲+贸易或矿难词，补World中国贸易与灾害簇 |
| 新增 | `lf_business_holiday_retail` | CoverageSynthesizer | 假日购物/零售消费多线索，补Business零售子簇 |
| 新增 | `lf_world_diplomacy_org` | CoverageSynthesizer | 联合国/外交/使馆等国际政治语篇，补World外交子簇 |
| 新增 | `lf_business_deal_finance` | CoverageSynthesizer | 并购IPO分红等交易词+公司语境，补Business公司行动 |
