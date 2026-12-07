# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 瞄准协同诈骗类：多账号互证同一导师、求助-救助链、收益吹捧净分、多账号晒收益，补足长文本覆盖；PrecisionSurgeon: 收紧两个负向判定边界：行情讨论限短串，短闲聊加求助/诈骗/吹捧守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_market_mechanics_discussion` | PrecisionSurgeon | 限制长串、多发言和求助，仅保留简短行情讨论 |
| 新增 | `lf_lex_profit_praise_vs_skeptic` | CoverageSynthesizer | 长文本收益吹捧净分高且多账号正向，反向压过质疑词才投票 |
| 新增 | `lf_multi_speaker_profit_claims` | CoverageSynthesizer | 两个以上不同账号各自给出具体收益金额，典型互证式吹捧 |
| 新增 | `lf_lex_devotion_vs_warning` | CoverageSynthesizer | 多账号对导师表达绝对崇拜式证言，净分高于警告词才投正 |
