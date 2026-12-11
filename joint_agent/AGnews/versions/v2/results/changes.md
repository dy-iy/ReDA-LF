# v1 → v2

本轮决策：混合协同（新增/修改/删除） LF。JointAgent: 新增3条商业、1条体育、1条科技规则；对3条问题LF收紧业务/体育/政治误伤边界。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_world_politics` | JointAgent | 保留高危世界词；政治角色遇商业/体育语境即弃权。 |
| 新增 | `lf_sports_match_report` | JointAgent | 体育赛事：教练/球队/赛季/比分多线索，排除财经冲突。 |
| 新增 | `lf_business_company_deal` | JointAgent | 商业并购/财报：公司主体+交易或业绩动作，排除体育政治。 |
| 新增 | `lf_business_currency_commodities` | JointAgent | 商业汇市商品：货币/油价+行情动作，覆盖财经短讯。 |
| 新增 | `lf_technology_product_gadgets` | JointAgent | 科技产品：无线/设备/平台/应用+发布语境，避商业财报。 |
