# v1 → v2

本轮决策：新增 LF。当前覆盖率仅约13%，但已覆盖样本准确率很高，说明应先增加高精度、可复用的整体评价模式，而不是放宽现有规则。本轮新增5个独立LF，分别覆盖直接负面影片评价、直接正面影片评价、第一人称喜爱/推荐、明确不推荐/避雷，以及推荐语与值得一看表达；主要风险是评论中引用其他影片或评价局部元素导致误标，因此新规则尽量要求 this/the movie/film 等整体指向并加入否定保护。

| 操作 | LF | 原因 |
| --- | --- | --- |
| 新增 | `lf_negative_direct_verdict` | 补充直接的负面整体判断，如 this movie is bad/boring/dull、I didn't like this film、was disappointed by this movie，覆盖现有强负面规则未命中的常见表达。 |
| 新增 | `lf_positive_direct_verdict` | 补充直接的正面整体判断，如 this movie is good/great/entertaining、this film is worth watching、one of the best movies，同时对 not bad 等明确肯定表达给正票。 |
| 新增 | `lf_positive_personal_enjoyment` | 增加第一人称整体喜好模式，覆盖 I liked/loved/enjoyed this film、had a great time watching it、this is my favorite movie 等高频正面信号，并避免仅靠局部褒义词。 |
| 新增 | `lf_negative_not_recommend` | 覆盖明确的避雷和不推荐表达，如 do not recommend this movie、don't waste your time、skip this film、not worth your time，不依赖宽泛负面词。 |
| 新增 | `lf_positive_recommended` | 补充推荐类表达，如 highly recommended、worth a watch/look/rental、must-watch，并对 not recommended、not worth 做弃权保护以减少反转误标。 |
