# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补齐长评中工艺吐槽、失望比较与正类赞美、瑕不掩瑜等残差子簇；PrecisionSurgeon: 收紧推荐/好评与尾部负面词的语境守卫，删除低收益LF。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_recommendation` | PrecisionSurgeon | 弱肯定需无条件/否定语境且全篇无强负面词 |
| 新增 | `lf_pos_craft_praise_lex` | CoverageSynthesizer | 正面：表演与制作赞美词净分，尾段加权 |
| 新增 | `lf_neg_craft_pacing_lex` | CoverageSynthesizer | 负面：节奏/剧本/演技吐槽词净分，尾段加权 |
| 新增 | `lf_pos_lasting_impact_lex` | CoverageSynthesizer | 正面：持久价值与情感冲击短语，抗轻微贬词 |
| 新增 | `lf_pos_flawed_but_worth` | CoverageSynthesizer | 正面：有瑕疵或罪恶快感式但仍值得的结构认可 |
