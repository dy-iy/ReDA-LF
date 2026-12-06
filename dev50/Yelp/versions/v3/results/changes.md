# v2 → v3

本轮决策：新增 LF。CoverageSynthesizer: 负类：长评尾段贬义净分、服务态度邻近、价值失望短语；正类：混合好评净正与推荐/最爱短语。；PrecisionSurgeon: 收紧感叹号正类：加入否定/转折守卫，混合情感一律弃权

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_lb_neg_tail_verdict` | CoverageSynthesizer | 长评后段加权贬义词净分，覆盖服务/食物混合差评 |
| 新增 | `lf_pos_gem_favorite` | CoverageSynthesizer | 推荐、隐藏宝藏、最爱等短语，补正类推荐簇 |
