# v1 → v2

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补强类别0：短线程良性对话、防冒充警示、行情调侃语篇；类别1：跨账号致谢链与私信引流；PrecisionSurgeon: 风险讨论LF误伤协同求助串，需加求助/顾问/推广守卫；删后微涨且覆盖低，提供双候选。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_independent_risk_discussion` | PrecisionSurgeon | 加求助/顾问/推广守卫，避免误判协同求助串 |
| 新增 | `lf_short_benign_conversation` | CoverageSynthesizer | 短线程无推广线索且有行情话题，判为无协同（类别0） |
| 新增 | `lf_impersonation_warning_thread` | CoverageSynthesizer | 社区防冒充/反诈骗广播且无推荐致谢，判为类别0 |
| 新增 | `lf_lex_banter_vs_pitch` | CoverageSynthesizer | 语篇净分：玩笑/行情讨论高而推广致谢词稀少，判为类别0 |
| 新增 | `lf_gratitude_chain_multispeaker` | CoverageSynthesizer | 多个不同账号对同一恩主表达感恩/改变人生，判为协同（类别1） |
