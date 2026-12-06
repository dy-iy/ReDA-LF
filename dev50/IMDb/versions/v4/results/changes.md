# v3 → v4

本轮决策：混合协同（新增/修改/删除） LF。CoverageSynthesizer: 在文本中部补足负向净极性，补全“虎头蛇尾/褒贬混合”的降级模式，并补充温和推荐式正向证据；PrecisionSurgeon: 三个LF删掉均掉分，故保留并收紧边界：推荐语境、尾部负面密度、末句优先判定。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 修改 | `lf_positive_recommendation` | PrecisionSurgeon | 排除条件式/替代式推荐及前置否定，避免推荐别的影片或带if的条件好评 |
| 修改 | `lf_new_pat_neg_contrast_downgrade` | PrecisionSurgeon | 要求尾部多个未被否定的负面词，单命中须为强判定且在末段，排除劝勿被吓退等正向语 |
| 新增 | `lf_pat_neg_disappoint_downplay` | CoverageSynthesizer | 覆盖“期望落空、勉强及格”的负向弱化表述，如 not very good、mediocre at best |
