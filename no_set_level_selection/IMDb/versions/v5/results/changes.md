# v4 → v5

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 补负类期望落差/明褒暗贬/懊悔敌对，补正类情感赞美/娱乐性，3负2正；PrecisionSurgeon: 三个LF均delete_delta_q为负，宜保留并收紧边界：补否定/条件/对比守卫，避免孤立词误伤

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_pos_endorsement_pattern` | PrecisionSurgeon | 强褒义无条件；弱褒义加if/probably/but/疑问前置守卫，避免'probably worth'误判 |
| 新增 | `lf_neg_expectation_gap_lex` | CoverageSynthesizer | 负类：抓住“本可以更好/落差/平庸”语篇，尾部加权 |
| 新增 | `lf_neg_regret_hostility_pattern` | CoverageSynthesizer | 负类：后悔观影/浪费生命/辱骂性定论，排除反讽佳作 |
| 新增 | `lf_pos_emotional_praise_lex` | CoverageSynthesizer | 正类：情感赞美与推荐语，尾部总结加权并扣负面词 |
| 新增 | `lf_neg_faint_praise_structural` | CoverageSynthesizer | 负类：明褒暗贬/勉强的肯定，需叠负面结果词才投票 |
