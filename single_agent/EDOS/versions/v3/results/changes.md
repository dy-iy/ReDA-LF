# v2 → v3

本轮决策：新增 LF。验证集覆盖率仅 5.4%，当前主要缺口是大量明显的群体贬损、去人性化关系话术和直接暴力威胁未被独立规则覆盖。本轮新增三个高精度、彼此独立的 LF，分别覆盖女性群体本质化贬损、incel/MGTOW 式去人性化词汇、直接针对女性的暴力威胁；这些都通过引用、报道、否定和中性讨论的弃权保护来降低误报风险。

| 操作 | LF | 原因 |
| --- | --- | --- |
| 新增 | `lf_sexist_women_nature` | 新增女性群体本质化贬损模式，覆盖 all/every/most women 类概括和 women are 负面特质句，并排除否定、反刻板印象和引用语境。 |
| 新增 | `lf_sexist_dehumanizing_tropes` | 新增去人性化关系话术模式，覆盖 used up、hit the wall、body count、hoe phase、hypergamous 等与女性指代共现的贬损表达。 |
| 新增 | `lf_sexist_direct_violence` | 新增直接暴力威胁模式，覆盖 kill/hang/burn/throw under bus 等针对 her 或 all women 的威胁，并对引用、玩笑、报道、否定和中性新闻语境弃权。 |
