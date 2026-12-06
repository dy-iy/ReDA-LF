# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 优先补 class0 多发言行情/技术辩论与币种对比，另设两条 class1 第三方交易者吹捧与亏损诱饵规则；PrecisionSurgeon: 收紧三处边界：价格辩论加回避守卫、证词词典加结构门槛、多导师证词放宽回收

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_altcoin_compare_debate_no_solicit` | CoverageSynthesizer | 多发言者比较币种/估值并互相反驳，且无导师与私联，判无协同 |
| 新增 | `lf_thirdparty_trader_help_praise` | CoverageSynthesizer | 多名发言者借第三方交易者策略/帮助并伴随获利叙事，判协同诈骗 |
| 新增 | `lf_loss_bait_with_trader_referral` | CoverageSynthesizer | 一人诉苦亏损求助、另一发言人顺势推出交易者/导师，判协同引流 |
