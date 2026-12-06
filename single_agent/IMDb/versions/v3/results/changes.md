# v2 → v3

本轮决策：新增 LF。本轮优先解决低覆盖缺口，新增5个独立高精度模式，分别覆盖正面冠词短语、负面冠词短语、最差评价、失望/不值表达和主动推荐/值得表达；所有规则加入否定或反讽排除，主要误标风险是反讽和混合评价，故对“not bad”“so bad it's good”“wouldn't recommend”等降为弃权。

| 操作 | LF | 原因 |
| --- | --- | --- |
| 新增 | `lf_positive_good_film_phrase` | 新增冠词加正面形容词加电影/影片的独立模式，覆盖现有规则未匹配的“a good movie”类整体好评，并排除“not a good movie”。 |
| 新增 | `lf_negative_bad_film_phrase` | 补充“a/the bad movie/film”类明确差评，排除“not a bad movie”和“so bad it's good”等反讽表达。 |
| 新增 | `lf_negative_worst_ever` | 覆盖“one of the worst movies”“worst film ever”等强负面表达，并排除“not the worst”这种弱化否定。 |
| 新增 | `lf_negative_disappointment_letdown` | 覆盖“major disappointment”“could have been better”“not worth it”等常见整体失望信号。 |
| 新增 | `lf_positive_recommend_it_worth` | 覆盖主动推荐“recommend it/this”、worth every penny、don't miss it、won't be disappointed，并排除否定推荐。 |
