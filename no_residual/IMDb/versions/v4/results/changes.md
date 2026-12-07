# v2 → v4

本轮决策：新增 LF。CoverageSynthesizer: 本轮主攻正面：尾部加权净极性、品质褒词、重看背书；负面补无聊语与拒绝句式。；PrecisionSurgeon: 三个高价值LF均不宜删除，收紧否定、假设与语境守卫以减少误伤

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_pos_quality_praise_guard` | CoverageSynthesizer | 密集品质褒义词且剔除否定式褒词，强负面词一票否决 |
| 新增 | `lf_neg_hyperbolic_dismissal` | CoverageSynthesizer | 回避/退款/弃看等强烈拒看句式；存在强正面背书则弃权 |
| 新增 | `lf_neg_boredom_dull_lexicon` | CoverageSynthesizer | 乏味/走神/想睡等负面体验词，尾部加权并抵消正面娱乐词 |
| 新增 | `lf_pos_rewatch_endorse_phrase` | CoverageSynthesizer | 重看/收藏/庆幸看过等正面背书短语，有极端负面词则弃权 |
| 新增 | `lf_pos_net_tail_positive` | CoverageSynthesizer | 正面词与负面词净差加尾部双倍权重，覆盖整体好评长评 |
