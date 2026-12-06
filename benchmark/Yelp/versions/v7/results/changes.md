# v6 → v7

本轮决策：新增 LF。CoverageSynthesizer: 补阴性：等待服务慢/温吞失望/劝退模式；补阳性：体验式褒扬/超预期推荐；PrecisionSurgeon: 收紧三个LF误伤边界：否定赞美排除肯定习语，尾段净赞排除最终否定，回访意图去除歧义短语。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_neg_redirect_pattern` | CoverageSynthesizer | 阴性cluster0：劝退/换店/浪费钱时间等明确反向推荐语用 |
| 新增 | `lf_neg_wait_service_lexicon` | CoverageSynthesizer | 阴性cluster1：慢服务、漏单、催问等待叙事加权判负 |
| 新增 | `lf_neg_lukewarm_disappoint` | CoverageSynthesizer | 阴性cluster2：无亮点/平庸/低于预期等温吞失望语判负 |
| 新增 | `lf_pos_experience_praise` | CoverageSynthesizer | 阳性cluster1/2：友好洁净专业等服务体验褒扬，尾段加权 |
| 新增 | `lf_pos_exceeded_hype` | CoverageSynthesizer | 阳性cluster0：超预期、成为新宠、还想再来等强推荐意图 |
