# v5 → v6

本轮决策：新增 LF。CoverageSynthesizer: 补Sports计分战报/联盟语境、Business贸易政策/公司业绩，兼Tech游戏主机。；PrecisionSurgeon: 三LF的delete_delta_q均为负(删除会掉分)，因此保留并做边界外科收紧：移除HTML标记的过宽触发、改子串匹配为正则词边界、增加商业与科技语义互斥守卫

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_tech_gaming_console` | CoverageSynthesizer | 瞄准Sci/Tech游戏与主机子簇：video game/console品牌/多人在线术语 |
| 新增 | `lf_sports_scoreline_recap` | CoverageSynthesizer | 瞄准Sports计分战报子簇：比分、得分点、lead/win短语联合判定 |
| 新增 | `lf_sports_league_context` | CoverageSynthesizer | 瞄准Sports赛季/阵容语境子簇：多词联盟术语≥2或单词+运动关键词 |
| 新增 | `lf_business_trade_policy` | CoverageSynthesizer | 瞄准Business贸易协定/政策子簇：free trade/tariff/export等+金额 |
| 新增 | `lf_business_company_results` | CoverageSynthesizer | 瞄准Business公司业绩子簇：季度利润/营收/利润率+数字组合 |
