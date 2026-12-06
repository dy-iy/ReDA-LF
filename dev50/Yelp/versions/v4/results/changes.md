# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 主攻负面服务/关店/失望尾部，兼补正面温暖体验与推荐重访；3条负面2条正面，LEX+结构模式。；PrecisionSurgeon: 收紧感叹号正面LF：加入否定、转折与结尾负面结论守卫，避免褒贬混合误判。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_exclaim_enthusiasm` | PrecisionSurgeon | 补充否定/转折/尾部负面模式，过滤先褒后贬的误伤。 |
| 新增 | `lf_neg_complaint_escalation` | CoverageSynthesizer | 瞄准等待/关店/冷漠/取消等投诉升级信号 |
| 新增 | `lf_pos_warm_experience_lb` | CoverageSynthesizer | 正面温暖体验净极性，尾部推荐语加权 |
| 新增 | `lf_pos_recommend_revisit` | CoverageSynthesizer | 推荐/重访/必试等正面语用结构，避开纯感叹 |
| 新增 | `lf_neg_tail_verdict_lb` | CoverageSynthesizer | 尾部总结段加权：失望/不推荐/不会再来 |
