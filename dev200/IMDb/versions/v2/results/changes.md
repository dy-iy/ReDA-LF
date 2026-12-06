# v1 → v2

本轮决策：新增 LF。CoverageSynthesizer: 双类均衡：长文尾部加权净极性、末段转折裁定、判词短语互补覆盖；PrecisionSurgeon: 两LF删后均降分，改为补否定/转折与他片语境守卫收紧边界

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_pos_netpolarity_tail` | CoverageSynthesizer | 正面簇：尾部加权净正分，抓结尾褒扬型长评 |
| 新增 | `lf_neg_netpolarity_tail` | CoverageSynthesizer | 负面簇：正文+后38%尾部加权净负分，覆盖长评 |
| 新增 | `lf_contrast_last_clause` | CoverageSynthesizer | 混合评：转折/总结词后末段极性裁定最终态度 |
| 新增 | `lf_neg_skip_verdict` | CoverageSynthesizer | 负面簇：劝阻/放弃类终结判词短语，高精度 |
| 新增 | `lf_pos_strong_endorse` | CoverageSynthesizer | 正面簇：值得看/必看/多年最佳等推荐判词 |
