# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。JointAgent: 补商业财报/金融/高管3条，加科技网页与体育报道各1条；三条问题LF加通用语境守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_sports_match_report` | JointAgent | 加购物节/电子游戏/天气季节守卫，防泛season/game误触 |
| 新增 | `lf_business_ceo_corporate` | JointAgent | 高管/董事会/公司任命类，配合体育战争守卫 |
| 新增 | `lf_scitech_web_software` | JointAgent | 瞄准微软/网页/软件平台题材，避开过拟合泛词并加体育守卫 |
| 新增 | `lf_business_finance_market` | JointAgent | 金融财经净分：商业词抵扣政治/体育词，覆盖市场交易题材 |
| 新增 | `lf_sports_team_report_generic` | JointAgent | 强化体育强线索+比分，排除购物节/电子游戏/天气季节 |
