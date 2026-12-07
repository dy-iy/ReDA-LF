# v2 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 主攻Negative：尾段对比净极性、服务失误叙事、温吞差评、预期落差；另1条Positive长文尾段褒扬。；PrecisionSurgeon: 三个高精度LF均保留，补否定/转折/条件作用域守卫，降低误报。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_return` | PrecisionSurgeon | 拦截推荐去别处、怀疑返回及转折负面语境 |
| 修改 | `lf_lexpos_net` | PrecisionSurgeon | 加否定与转折后负面词守卫，防止正面词误伤负面评论 |
| 新增 | `lf_neg_contrast_net` | CoverageSynthesizer | 长文先褒后贬，转折/结尾段负向词加倍，净负投票Negative |
| 新增 | `lf_neg_faint_verdict` | CoverageSynthesizer | 温吞差评与劝退结论：just okay/mediocre/不值得再来，覆盖中间派负评 |
| 新增 | `lf_neg_service_fail_narr` | CoverageSynthesizer | 抱怨叙事：久等/反复催问/态度恶劣/上错单，两类线索同现判负 |
