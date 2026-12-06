# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 重点补负类：投诉净极性语篇打分、劝退/差评模式、服务摩擦叙事；正类补肯定式背书与净极性总结段。；PrecisionSurgeon: 三个正类LF删除收益均为负，保留并用否定/转折/负面总评守卫收紧边界。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_pos_lexicon_weighted` | CoverageSynthesizer | 正类净极性：正向词显著多于负面词且结尾段仍偏正才投1，抑制褒贬混合误判 |
| 新增 | `lf_neg_dismissal_pattern` | CoverageSynthesizer | 负类高精度劝退/不再光顾/不值得/差评星数等显式否定表述 |
| 新增 | `lf_neg_lexicon_weighted` | CoverageSynthesizer | 长评负面净极性，否定短语加双倍权重，后40%总结段加权，净差达标才投负 |
| 新增 | `lf_pos_endorsement_pattern` | CoverageSynthesizer | 正类显式背书：强烈推荐、还会再来、新欢、从不失望、五星/满分 |
| 新增 | `lf_neg_service_friction` | CoverageSynthesizer | 负类服务摩擦叙事：等位/上错/遗忘等摩擦线索多且强负面词占优、正词稀少 |
