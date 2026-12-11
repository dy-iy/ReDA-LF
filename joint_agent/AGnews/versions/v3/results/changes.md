# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。JointAgent: 新增商业/科技/体育规则，收紧三条问题LF边界。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_business_company_deal` | JointAgent | 收紧为强交易/财务词，排除科技与政治误伤 |
| 新增 | `lf_business_market_metrics` | JointAgent | 商业财经指标组合，互补已有经济规则 |
| 新增 | `lf_sports_roster_transaction` | JointAgent | 体育阵容/合同/伤病交易，补比赛报告外 |
| 新增 | `lf_business_retail_consumer` | JointAgent | 零售消费与购物季信号，避开科技产品评测 |
| 新增 | `lf_scitech_space_earth` | JointAgent | 太空/地球科研双信号，覆盖科技长尾 |
