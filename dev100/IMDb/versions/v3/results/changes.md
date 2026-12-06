# v2 → v3

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 聚焦两类的残差子簇：改编/原著落差、乏味拖沓两条负面；怀旧经典、强烈褒奖两条正面；补一条“先扬后抑式敷衍好评”结构型负面。；PrecisionSurgeon: 删正向推荐LF；收紧worth-endorse与正向词典的否定/转折守卫。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_recommendation` | PrecisionSurgeon | 加否定/转折/假设守卫，避免跨片推荐误判 |
| 新增 | `lf_res_pos_nostalgia_enduring` | CoverageSynthesizer | 瞄准童年怀旧、历久弥新正面子簇，尾部加权，负面反向抑制 |
| 新增 | `lf_res_pos_superlative_praise` | CoverageSynthesizer | 瞄准高强度褒奖/被低估佳作子簇，须≥2个褒义词且净差占优 |
| 新增 | `lf_res_neg_faint_praise_letdown` | CoverageSynthesizer | 识别先扬后抑、欲扬实抑的敷衍好评语用结构，判负面 |
