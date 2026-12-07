# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 补负类召回，新增强抱怨、警示问句、卫生服务失败及正类热情推荐、尾部总评净平衡；PrecisionSurgeon: 保留高价值正向LF；用转折、否定与整体负面语境守卫收紧三个LF边界

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_pos_overall_tail_balance` | CoverageSynthesizer | 尾部总评极性加权，处理褒贬混合长文 |
| 新增 | `lf_neg_strong_complaint_balance` | CoverageSynthesizer | 强负面短语加尾部加权，覆盖明确后悔与不推荐的长评 |
| 新增 | `lf_neg_food_service_failure` | CoverageSynthesizer | 卫生/食物/服务失败线索，补负类具体体验 |
| 新增 | `lf_pos_enthusiastic_recommendation` | CoverageSynthesizer | 热情推荐与感叹号加权，补正类强烈好评 |
| 新增 | `lf_neg_rhetorical_warning` | CoverageSynthesizer | 反问与劝退警示句组合，识别投诉式负面叙事 |
