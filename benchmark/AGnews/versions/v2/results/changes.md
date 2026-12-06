# v1 → v2

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 主攻Business召回，辅以板球Test赛与中东核问题残差；用结构链接、金融词表与领域术语补边界。；PrecisionSurgeon: 对政治、计算机、科学三个高误伤LF加业务/体育/媒体语境守卫，保留核心触发。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_world_politics` | PrecisionSurgeon | 政治词常出现在公司高管和体育头衔；用商业/体育语境且无外交强信号时弃权。 |
| 新增 | `lf_business_fx_commodities` | CoverageSynthesizer | 瞄准美元/欧元/油价/债市残差，强金融信号共现才判Business。 |
| 新增 | `lf_world_mideast_nuclear` | CoverageSynthesizer | 覆盖伊朗核问题/巴勒斯坦残差，中东实体与核武词共现判World。 |
| 新增 | `lf_sports_cricket_terms` | CoverageSynthesizer | 瞄准板球Test/国家队残差，cricket加 innings/wicket 等术语判Sports。 |
| 新增 | `lf_business_corporate_action` | CoverageSynthesizer | 补并购/股权/财报类Business残差，强公司行动词优先。 |
