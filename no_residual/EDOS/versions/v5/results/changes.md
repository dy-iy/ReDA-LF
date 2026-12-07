# v4 → v5

本轮决策：新增 LF。CoverageSynthesizer: 补0类分析/平等/转述框架，补1类性物化与女权辱称；PrecisionSurgeon: 三条LF精度低，均未获删除收益，故收紧边界而非删除：去掉泛化动词、泛化报告词与无女性指向的修饰语。

| 操作 | LF | 来源专家 | 原因 |
| --- | --- | --- | --- |
| 新增 | `lf_not_sexist_hypothetical_reported_speech` | CoverageSynthesizer | 假设或转述他人言论框架，避免误判引用 |
| 新增 | `lf_sexist_feminist_derogation` | CoverageSynthesizer | feminist 邻接侮辱词且无否定，判性别歧视 |
| 新增 | `lf_sexist_sexual_use_target` | CoverageSynthesizer | 女性词邻近性使用/交易化贬低短语，判性别歧视 |
