# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 主攻负面召回（3条）与新正负词典/反讽结构，长文本尾部加权突破覆盖；PrecisionSurgeon: 正类三LF均需收紧否定/转折边界；仅推荐LF可考虑删除但保留修复版

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_recommendation` | PrecisionSurgeon | 加宽否定窗口并整句否决含贬义结论的推荐语 |
| 新增 | `lf_neg_lex_contrast_tail` | CoverageSynthesizer | 负面词尾部加权并扣除褒义词，压制混合长评误报 |
| 新增 | `lf_neg_regret_counterfactual` | CoverageSynthesizer | 反事实遗憾与劝退短语，抓平庸片负面定论 |
| 新增 | `lf_pos_worth_watching` | CoverageSynthesizer | 推荐观看与经久耐看短语，补正类高精度覆盖 |
| 新增 | `lf_neg_dissent_positive_reviews` | CoverageSynthesizer | 反驳好评/质疑盛赞，命中逆行负面长评子簇 |
